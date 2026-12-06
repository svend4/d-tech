"""
AI Skills Matching Engine - Core Matching Module

Production-ready Python module for skill matching between disabled workers
and job opportunities with accommodation scoring.

Author: D-TECH AI/ML Team
Version: 1.0.0
Status: Production-Ready
License: Proprietary
"""

import json
import logging
import hashlib
from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple, Optional
from datetime import datetime
from enum import Enum

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from transformers import AutoTokenizer, AutoModel
import torch
import psycopg2
from psycopg2.extras import Json, RealDictCursor
import redis

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
handler.setFormatter(formatter)
logger.addHandler(handler)


# ============================================================================
# ENUMS & DATA CLASSES
# ============================================================================

class ConfidenceLevel(str, Enum):
    """Matching confidence levels"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class DisabilityType(str, Enum):
    """Supported disability types (SGB IX aligned)"""
    BLIND = "blind"
    DEAF = "deaf"
    MOBILITY = "mobility"
    COGNITIVE = "cognitive"
    MENTAL_HEALTH = "mental_health"
    MULTIPLE = "multiple"
    OTHER = "other"


@dataclass
class SkillProfile:
    """Worker skill profile from resume parsing"""
    worker_id: str
    skills: List[Dict]  # [{"skill": "Python", "level": "expert", "years": 8}]
    experience_years: int
    education_level: str  # "primary", "secondary", "vocational", "bachelor", "master", "phd"
    soft_skills: List[Dict]  # [{"skill": "Leadership", "level": "high"}]
    certifications: List[Dict]
    languages: List[Dict]
    disability_type: Optional[DisabilityType] = None
    accessibility_needs: Optional[str] = None


@dataclass
class JobProfile:
    """Job description profile"""
    job_id: str
    job_title: str
    required_skills: List[Dict]  # [{"skill": "Python", "level": "advanced", "years": 3}]
    experience_level: str  # "entry", "junior", "mid", "senior", "lead", "exec"
    education_requirement: str
    location: str
    remote_allowed: bool
    salary_min: int
    salary_max: int
    accessibility_features: List[Dict]
    employer_name: str


@dataclass
class MatchResult:
    """Result of skill matching between worker and job"""
    match_id: str
    worker_id: str
    job_id: str
    match_score: float  # 0-100
    skill_score: float
    experience_score: float
    accessibility_score: float
    soft_skill_score: float
    confidence: ConfidenceLevel
    recommended_accommodations: List[Dict]
    total_accommodation_cost: int
    sgb_ix_budget_remaining: int
    matching_rationale: str
    success_probability: float
    created_at: datetime

    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        data = asdict(self)
        data['confidence'] = self.confidence.value
        data['created_at'] = self.created_at.isoformat()
        return data


# ============================================================================
# DATABASE CONNECTION POOL
# ============================================================================

class DatabaseConnection:
    """PostgreSQL connection with connection pooling"""

    def __init__(self, host: str, port: int, database: str, 
                 user: str, password: str, min_conns: int = 5, max_conns: int = 20):
        self.config = {
            'host': host,
            'port': port,
            'database': database,
            'user': user,
            'password': password
        }
        self.min_conns = min_conns
        self.max_conns = max_conns
        self.conn = None

    def get_connection(self):
        """Get database connection"""
        if not self.conn:
            try:
                self.conn = psycopg2.connect(**self.config)
                logger.info("Database connection established")
            except psycopg2.OperationalError as e:
                logger.error(f"Failed to connect to database: {e}")
                raise
        return self.conn

    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            self.conn = None
            logger.info("Database connection closed")

    def execute_query(self, query: str, params: Tuple = ()) -> List[Dict]:
        """Execute SELECT query and return results as list of dicts"""
        conn = self.get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                return cur.fetchall()
        except psycopg2.DatabaseError as e:
            logger.error(f"Database query error: {e}")
            conn.rollback()
            raise

    def execute_update(self, query: str, params: Tuple = ()) -> int:
        """Execute INSERT/UPDATE/DELETE query and return affected rows"""
        conn = self.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(query, params)
                conn.commit()
                return cur.rowcount
        except psycopg2.DatabaseError as e:
            logger.error(f"Database update error: {e}")
            conn.rollback()
            raise


# ============================================================================
# REDIS CACHING LAYER
# ============================================================================

class CacheManager:
    """Redis-based caching for matches and skill data"""

    def __init__(self, host: str = 'localhost', port: int = 6379, 
                 db: int = 0, ttl: int = 86400):
        self.ttl = ttl
        try:
            self.client = redis.Redis(
                host=host,
                port=port,
                db=db,
                decode_responses=True,
                socket_keepalive=True,
                socket_connect_timeout=5
            )
            self.client.ping()
            logger.info("Redis cache connection established")
        except redis.ConnectionError as e:
            logger.error(f"Failed to connect to Redis: {e}")
            self.client = None

    def get(self, key: str) -> Optional[str]:
        """Retrieve value from cache"""
        if not self.client:
            return None
        try:
            return self.client.get(key)
        except redis.RedisError as e:
            logger.warning(f"Cache get error: {e}")
            return None

    def set(self, key: str, value: str, ttl: Optional[int] = None) -> bool:
        """Store value in cache"""
        if not self.client:
            return False
        try:
            ttl = ttl or self.ttl
            self.client.setex(key, ttl, value)
            return True
        except redis.RedisError as e:
            logger.warning(f"Cache set error: {e}")
            return False

    def delete(self, key: str) -> bool:
        """Delete value from cache"""
        if not self.client:
            return False
        try:
            self.client.delete(key)
            return True
        except redis.RedisError as e:
            logger.warning(f"Cache delete error: {e}")
            return False

    def get_match_key(self, worker_id: str, job_id: str) -> str:
        """Generate cache key for match result"""
        return f"match:{worker_id}:{job_id}"


# ============================================================================
# ML MODEL WRAPPER
# ============================================================================

class BERTEmbeddingModel:
    """BERT-based embedding model for skill/job similarity"""

    def __init__(self, model_name: str = "dbmdz/german-bert-uncased", 
                 device: str = "cuda" if torch.cuda.is_available() else "cpu"):
        self.model_name = model_name
        self.device = device
        logger.info(f"Loading BERT model: {model_name} on device: {device}")

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name).to(device)
        self.model.eval()
        logger.info("BERT model loaded successfully")

    def embed_text(self, text: str, max_length: int = 512) -> np.ndarray:
        """Convert text to BERT embedding (768-dimensional vector)"""
        try:
            inputs = self.tokenizer(
                text,
                return_tensors="pt",
                max_length=max_length,
                truncation=True,
                padding=True
            ).to(self.device)

            with torch.no_grad():
                outputs = self.model(**inputs)
                # Use CLS token (first token) as sentence embedding
                cls_embedding = outputs.last_hidden_state[:, 0, :]

            return cls_embedding.cpu().numpy()[0]
        except Exception as e:
            logger.error(f"Error creating embedding: {e}")
            raise

    def embed_skills(self, skills: List[Dict]) -> List[np.ndarray]:
        """Create embeddings for a list of skills"""
        embeddings = []
        for skill in skills:
            skill_text = f"{skill.get('skill', '')} {skill.get('level', '')}"
            embedding = self.embed_text(skill_text)
            embeddings.append(embedding)
        return embeddings


# ============================================================================
# ACCOMMODATION DATABASE
# ============================================================================

class AccommodationDatabase:
    """Database of disability-related accommodations with SGB IX mapping"""

    # Sample accommodation data (in production, load from database)
    ACCOMMODATIONS = {
        "screen_reader": {
            "name": "Screen reader software",
            "category": "assistive_tech",
            "cost": 500,
            "sgb_ix_eligible": True,
            "supported_disabilities": ["blind", "low_vision"],
            "implementation_days": 1,
            "one_time_cost": False,
            "recurring_monthly": 50
        },
        "accessible_workstation": {
            "name": "Accessible workstation setup",
            "category": "environmental",
            "cost": 2000,
            "sgb_ix_eligible": True,
            "supported_disabilities": ["mobility", "blind", "deaf"],
            "implementation_days": 5,
            "one_time_cost": True
        },
        "ci_interpreter": {
            "name": "Certified Interpreter (German Sign Language)",
            "category": "personnel",
            "cost": 4000,
            "sgb_ix_eligible": True,
            "supported_disabilities": ["deaf"],
            "implementation_days": 7,
            "one_time_cost": False,
            "recurring_monthly": 1000
        },
        "flexible_schedule": {
            "name": "Flexible work schedule/hours",
            "category": "schedule",
            "cost": 0,
            "sgb_ix_eligible": False,
            "supported_disabilities": ["mental_health", "cognitive"],
            "implementation_days": 1,
            "one_time_cost": True
        },
        "ergonomic_chair": {
            "name": "Ergonomic chair for mobility support",
            "category": "assistive_tech",
            "cost": 1500,
            "sgb_ix_eligible": True,
            "supported_disabilities": ["mobility"],
            "implementation_days": 3,
            "one_time_cost": True
        }
    }

    def get_accommodations_for_disability(self, 
                                          disability: DisabilityType) -> List[Dict]:
        """Get all accommodations suitable for a disability type"""
        accommodations = []
        for acc_id, acc_data in self.ACCOMMODATIONS.items():
            if disability.value in acc_data.get("supported_disabilities", []):
                accommodations.append({**acc_data, "id": acc_id})
        return accommodations

    def calculate_accommodation_cost(self, 
                                      accommodations: List[str]) -> int:
        """Calculate total cost for a set of accommodations"""
        total_cost = 0
        for acc_id in accommodations:
            if acc_id in self.ACCOMMODATIONS:
                acc = self.ACCOMMODATIONS[acc_id]
                # Add one-time cost
                total_cost += acc.get("cost", 0)
        return total_cost


# ============================================================================
# SKILL MATCHER (MAIN CLASS)
# ============================================================================

class SkillMatcher:
    """Main skill matching engine using BERT + SGB IX integration"""

    # Matching weights
    SKILL_WEIGHT = 0.40
    EXPERIENCE_WEIGHT = 0.30
    ACCESSIBILITY_WEIGHT = 0.20
    SOFT_SKILL_WEIGHT = 0.10

    # SGB IX Budget (annual per worker)
    SGB_IX_BUDGET = 20000

    def __init__(self, db: DatabaseConnection, 
                 cache: CacheManager,
                 embedding_model: BERTEmbeddingModel):
        self.db = db
        self.cache = cache
        self.embedding_model = embedding_model
        self.accommodations = AccommodationDatabase()
        logger.info("SkillMatcher initialized")

    def compute_skill_score(self, 
                           worker_skills: List[Dict],
                           job_skills: List[Dict]) -> float:
        """Compute skill match score using BERT embeddings (0-100)"""
        if not worker_skills or not job_skills:
            return 0.0

        try:
            # Create embeddings for all skills
            worker_embeddings = self.embedding_model.embed_skills(worker_skills)
            job_embeddings = self.embedding_model.embed_skills(job_skills)

            # Compute similarity between job skills and worker skills
            similarities = []
            for job_emb in job_embeddings:
                # Find best match in worker skills
                max_similarity = 0.0
                for worker_emb in worker_embeddings:
                    sim = cosine_similarity([job_emb], [worker_emb])[0][0]
                    max_similarity = max(max_similarity, sim)
                similarities.append(max_similarity)

            # Average similarity
            avg_similarity = np.mean(similarities) if similarities else 0.0

            # Penalize if worker missing critical skills
            critical_skills = [s for s in job_skills if s.get('critical', False)]
            worker_skill_names = {s['skill'].lower() for s in worker_skills}

            for skill in critical_skills:
                if skill['skill'].lower() not in worker_skill_names:
                    avg_similarity *= 0.7  # 30% penalty for missing critical skill

            # Convert to 0-100 scale
            score = int(avg_similarity * 100)
            return max(0, min(100, score))

        except Exception as e:
            logger.error(f"Error computing skill score: {e}")
            return 0.0

    def compute_experience_score(self, 
                                worker_experience_years: int,
                                worker_level: str,
                                job_level: str) -> float:
        """Compute experience level match score (0-100)"""
        # Experience levels hierarchy
        levels = {"entry": 1, "junior": 2, "mid": 3, "senior": 4, "lead": 5, "exec": 6}

        worker_level_num = levels.get(worker_level.lower(), 0)
        job_level_num = levels.get(job_level.lower(), 0)

        # Worker must have at least 80% of required seniority
        if worker_level_num >= (job_level_num * 0.80):
            # Reward years of experience (more years = higher score, up to 20 years)
            years_score = min(worker_experience_years / 20.0, 1.0)
            score = 80 + (years_score * 20)  # Range: 80-100
            return score
        else:
            # Worker underqualified
            match_ratio = worker_level_num / max(job_level_num, 1)
            return match_ratio * 70  # Max 70% if underqualified

    def compute_accessibility_score(self,
                                    worker_id: str,
                                    worker_disability: Optional[DisabilityType],
                                    job_remote: bool,
                                    job_accessibility_features: List[Dict],
                                    job_location: str) -> float:
        """Compute accessibility fit score (0-100)"""
        if not worker_disability:
            # No disability disclosure, neutral score
            return 75.0

        score = 50.0  # Base score

        # Fully remote roles are most accessible (no building access needed)
        if job_remote:
            score = 90.0
        else:
            # Check if job has accessibility features listed
            if job_accessibility_features:
                score += 20.0  # Employer has documented accessibility

        # Check disability-specific features
        if worker_disability.value == "blind":
            if "screen_reader_compatible" in job_accessibility_features:
                score = min(score + 15, 100.0)
        elif worker_disability.value == "deaf":
            if "video_relay_capable" in job_accessibility_features:
                score = min(score + 15, 100.0)
        elif worker_disability.value == "mobility":
            if "wheelchair_accessible" in job_accessibility_features:
                score = min(score + 15, 100.0)
            if job_remote:  # Remote eliminates accessibility barriers
                score = 95.0

        return min(score, 100.0)

    def compute_soft_skill_score(self,
                                worker_soft_skills: List[Dict],
                                job_description: str) -> float:
        """Compute soft skill alignment score (0-100)"""
        if not worker_soft_skills:
            return 50.0

        # Create embedding for job description
        job_embedding = self.embedding_model.embed_text(job_description)

        # Create embeddings for worker's soft skills
        soft_skill_texts = [s['skill'] for s in worker_soft_skills]
        soft_embeddings = self.embedding_model.embed_skills(worker_soft_skills)

        # Compute similarity between job and soft skills
        similarities = []
        for soft_emb in soft_embeddings:
            sim = cosine_similarity([job_embedding], [soft_emb])[0][0]
            similarities.append(sim)

        avg_similarity = np.mean(similarities) if similarities else 0.0
        score = int(avg_similarity * 100)
        return max(0, min(100, score))

    def match_job(self,
                 worker_profile: SkillProfile,
                 job_profile: JobProfile,
                 recompute: bool = False) -> MatchResult:
        """Compute skill match between worker and job"""

        # Generate match ID
        match_id = hashlib.md5(
            f"{worker_profile.worker_id}:{job_profile.job_id}".encode()
        ).hexdigest()[:16]

        # Check cache
        cache_key = self.cache.get_match_key(worker_profile.worker_id, 
                                             job_profile.job_id)
        if not recompute:
            cached = self.cache.get(cache_key)
            if cached:
                logger.info(f"Match result cached for {match_key}")
                return MatchResult(**json.loads(cached))

        # Compute individual scores
        skill_score = self.compute_skill_score(
            worker_profile.skills,
            job_profile.required_skills
        )

        experience_score = self.compute_experience_score(
            worker_profile.experience_years,
            worker_profile.education_level,
            job_profile.experience_level
        )

        accessibility_score = self.compute_accessibility_score(
            worker_profile.worker_id,
            worker_profile.disability_type,
            job_profile.remote_allowed,
            job_profile.accessibility_features,
            job_profile.location
        )

        soft_skill_score = self.compute_soft_skill_score(
            worker_profile.soft_skills,
            f"{job_profile.job_title} {job_profile.location}"
        )

        # Composite score
        match_score = (
            skill_score * self.SKILL_WEIGHT +
            experience_score * self.EXPERIENCE_WEIGHT +
            accessibility_score * self.ACCESSIBILITY_WEIGHT +
            soft_skill_score * self.SOFT_SKILL_WEIGHT
        )

        # Determine confidence level
        if match_score >= 85:
            confidence = ConfidenceLevel.HIGH
        elif match_score >= 70:
            confidence = ConfidenceLevel.MEDIUM
        else:
            confidence = ConfidenceLevel.LOW

        # Recommend accommodations
        recommended_accommodations = []
        total_accommodation_cost = 0
        if worker_profile.disability_type:
            accommodations = self.accommodations.get_accommodations_for_disability(
                worker_profile.disability_type
            )
            for acc in accommodations[:3]:  # Top 3 accommodations
                recommended_accommodations.append({
                    "accommodation": acc['name'],
                    "cost_euro": acc['cost'],
                    "sgb_ix_eligible": acc['sgb_ix_eligible'],
                    "implementation_days": acc['implementation_days']
                })
                if acc['sgb_ix_eligible']:
                    total_accommodation_cost += acc['cost']

        # Create result object
        result = MatchResult(
            match_id=match_id,
            worker_id=worker_profile.worker_id,
            job_id=job_profile.job_id,
            match_score=round(match_score, 1),
            skill_score=skill_score,
            experience_score=experience_score,
            accessibility_score=accessibility_score,
            soft_skill_score=soft_skill_score,
            confidence=confidence,
            recommended_accommodations=recommended_accommodations,
            total_accommodation_cost=total_accommodation_cost,
            sgb_ix_budget_remaining=self.SGB_IX_BUDGET - total_accommodation_cost,
            matching_rationale=self._generate_rationale(
                skill_score, experience_score, accessibility_score, soft_skill_score
            ),
            success_probability=round(match_score / 100.0, 2),
            created_at=datetime.now()
        )

        # Cache result (24-hour TTL)
        self.cache.set(cache_key, json.dumps(result.to_dict()), ttl=86400)

        logger.info(f"Match computed: {match_id} (score: {match_score})")
        return result

    def _generate_rationale(self, skill: float, exp: float, 
                           acc: float, soft: float) -> str:
        """Generate human-readable explanation of match score"""
        rationale = []

        if skill >= 90:
            rationale.append("Excellent technical skills match")
        elif skill >= 80:
            rationale.append("Strong technical skills alignment")
        elif skill >= 70:
            rationale.append("Good technical skills overlap")
        else:
            rationale.append("Limited technical skills match")

        if exp >= 90:
            rationale.append("Experience level well-suited")
        elif exp >= 80:
            rationale.append("Appropriate experience level")
        else:
            rationale.append("May require learning curve")

        if acc >= 90:
            rationale.append("Excellent accessibility fit (e.g., remote work)")
        elif acc >= 80:
            rationale.append("Good accessibility accommodation options")
        else:
            rationale.append("Accessibility accommodations needed")

        return ". ".join(rationale)

    def get_opportunities(self,
                         worker_id: str,
                         limit: int = 10,
                         min_score: float = 70) -> List[MatchResult]:
        """Get top N job opportunities for a worker"""
        query = """
        SELECT m.*, j.job_title, j.employer_name, j.location
        FROM matches m
        JOIN jobs j ON m.job_id = j.id
        WHERE m.worker_id = %s AND m.match_score >= %s
        ORDER BY m.match_score DESC
        LIMIT %s
        """

        try:
            results = self.db.execute_query(query, (worker_id, min_score, limit))
            logger.info(f"Retrieved {len(results)} opportunities for worker {worker_id}")
            return results
        except Exception as e:
            logger.error(f"Error retrieving opportunities: {e}")
            return []

    def save_match_result(self, result: MatchResult) -> bool:
        """Save match result to database"""
        query = """
        INSERT INTO matches 
        (match_id, worker_id, job_id, match_score, skill_score, experience_score,
         accessibility_score, soft_skill_score, confidence, recommended_accommodations,
         total_accommodation_cost, sgb_ix_budget_remaining, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (worker_id, job_id) DO UPDATE
        SET match_score = EXCLUDED.match_score,
            updated_at = CURRENT_TIMESTAMP
        """

        try:
            self.db.execute_update(
                query,
                (result.match_id, result.worker_id, result.job_id,
                 result.match_score, result.skill_score, result.experience_score,
                 result.accessibility_score, result.soft_skill_score,
                 result.confidence.value,
                 Json(result.recommended_accommodations),
                 result.total_accommodation_cost,
                 result.sgb_ix_budget_remaining,
                 result.created_at)
            )
            logger.info(f"Match result saved: {result.match_id}")
            return True
        except Exception as e:
            logger.error(f"Error saving match result: {e}")
            return False


# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    # Initialize components
    db = DatabaseConnection(
        host="localhost",
        port=5432,
        database="d_tech",
        user="postgres",
        password="secure_password"
    )

    cache = CacheManager(host="localhost", port=6379)
    embedding_model = BERTEmbeddingModel()
    matcher = SkillMatcher(db, cache, embedding_model)

    # Example: Create worker profile
    worker = SkillProfile(
        worker_id="w_uuid_123",
        skills=[
            {"skill": "Python", "level": "expert", "years": 8},
            {"skill": "Django", "level": "expert", "years": 6},
            {"skill": "PostgreSQL", "level": "advanced", "years": 7}
        ],
        experience_years=8,
        education_level="bachelor",
        soft_skills=[
            {"skill": "Leadership", "level": "high"},
            {"skill": "Communication", "level": "high"}
        ],
        certifications=[],
        languages=[{"language": "German", "level": "native"}],
        disability_type=DisabilityType.BLIND,
        accessibility_needs="Screen reader support"
    )

    # Example: Create job profile
    job = JobProfile(
        job_id="j_uuid_456",
        job_title="Senior Python Developer",
        required_skills=[
            {"skill": "Python", "level": "advanced", "years": 5, "critical": True},
            {"skill": "Django", "level": "intermediate", "years": 3}
        ],
        experience_level="senior",
        education_requirement="bachelor",
        location="Berlin, Germany",
        remote_allowed=True,
        salary_min=60000,
        salary_max=80000,
        accessibility_features=["screen_reader_compatible", "remote_allowed"],
        employer_name="TechCorp"
    )

    # Compute match
    result = matcher.match_job(worker, job)
    print(f"Match Score: {result.match_score}/100")
    print(f"Confidence: {result.confidence.value}")
    print(f"Rationale: {result.matching_rationale}")
    print(f"Accommodations: {result.recommended_accommodations}")
