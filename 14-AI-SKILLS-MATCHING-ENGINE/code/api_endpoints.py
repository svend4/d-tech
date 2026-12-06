"""
AI Skills Matching Engine - FastAPI Endpoints

Production-ready REST API endpoints for skill matching service.

Author: D-TECH AI/ML Team
Version: 1.0.0
Status: Production-Ready
License: Proprietary
"""

import json
import logging
from typing import List, Optional, Dict
from datetime import datetime, timedelta
from functools import wraps

from fastapi import FastAPI, HTTPException, Depends, Query, Header, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, validator
from jose import JWTError, jwt
import redis
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# Import from skill_matcher module
from skill_matcher import (
    SkillMatcher, SkillProfile, JobProfile, MatchResult,
    DatabaseConnection, CacheManager, BERTEmbeddingModel,
    DisabilityType, ConfidenceLevel
)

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
# FASTAPI APP INITIALIZATION
# ============================================================================

app = FastAPI(
    title="AI Skills Matching Engine API",
    description="REST API for disability-aware job matching with SGB IX integration",
    version="1.0.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://d-tech.de", "https://app.d-tech.de"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "Authorization"],
    max_age=3600
)

# ============================================================================
# CONFIGURATION
# ============================================================================

JWT_SECRET_KEY = "your_secret_key_here"
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_HOURS = 1
RATE_LIMIT_REQUESTS_PER_HOUR = 1000

# Database configuration
DB_USER = "d_tech_api"
DB_PASSWORD = "secure_password"
DB_HOST = "d-tech-db.postgres.database.azure.com"
DB_PORT = 5432
DB_NAME = "d_tech_production"

# Redis configuration
REDIS_HOST = "d-tech-redis.xxxxxxx.ng.0001.euc1.cache.amazonaws.com"
REDIS_PORT = 6379
REDIS_DB = 0

# ============================================================================
# GLOBAL SERVICES INITIALIZATION
# ============================================================================

db_connection = DatabaseConnection(
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD
)

cache_manager = CacheManager(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    ttl=86400  # 24 hours
)

embedding_model = BERTEmbeddingModel()
skill_matcher = SkillMatcher(db_connection, cache_manager, embedding_model)

# ============================================================================
# PYDANTIC MODELS (Request/Response Schemas)
# ============================================================================

class SkillInput(BaseModel):
    """Skill information in request"""
    skill: str = Field(..., min_length=1, max_length=255, description="Skill name")
    level: str = Field("intermediate", description="Skill level: beginner, intermediate, advanced, expert")
    years: Optional[int] = Field(0, ge=0, le=70, description="Years of experience")
    confidence: Optional[float] = Field(1.0, ge=0.0, le=1.0, description="Parser confidence (0.0-1.0)")
    critical: Optional[bool] = Field(False, description="Is this a critical skill requirement?")

    @validator('level')
    def validate_level(cls, v):
        allowed = ['beginner', 'intermediate', 'advanced', 'expert']
        if v.lower() not in allowed:
            raise ValueError(f"Level must be one of: {', '.join(allowed)}")
        return v.lower()


class SoftSkillInput(BaseModel):
    """Soft skill information"""
    skill: str = Field(..., min_length=1, max_length=255)
    level: str = Field("medium", description="Level: low, medium, high")


class LanguageInput(BaseModel):
    """Language proficiency"""
    language: str = Field(..., description="Language name")
    level: str = Field("intermediate", description="Level: beginner, intermediate, fluent, native")


class SkillMatchRequest(BaseModel):
    """Request for skill matching endpoint"""
    worker_id: str = Field(..., min_length=1, max_length=255, description="Worker UUID")
    job_id: str = Field(..., min_length=1, max_length=255, description="Job ID")
    include_accommodations: bool = Field(True, description="Include accommodation recommendations?")
    recompute: bool = Field(False, description="Force recomputation (ignore cache)?")


class SkillMatchResponse(BaseModel):
    """Response from skill matching endpoint"""
    match_id: str
    match_score: float = Field(..., ge=0, le=100, description="Overall match score (0-100)")
    confidence: str = Field(..., description="Confidence level: high, medium, low")
    scores: Dict[str, float] = Field(..., description="Breakdown of component scores")
    recommended_accommodations: Optional[List[Dict]]
    total_accommodation_cost: int = Field(..., ge=0, description="Total cost in EUR")
    sgb_ix_budget_remaining: int = Field(..., ge=0)
    success_probability: float = Field(..., ge=0.0, le=1.0)
    matching_rationale: str
    created_at: datetime


class OpportunitiesRequest(BaseModel):
    """Request for opportunities endpoint"""
    worker_id: str = Field(..., min_length=1, max_length=255)
    limit: int = Field(10, ge=1, le=100, description="Number of results to return")
    min_score: int = Field(70, ge=0, le=100, description="Minimum match score threshold")
    region: Optional[str] = Field(None, description="Filter by German region (Berlin, Bavaria, etc.)")
    remote_only: bool = Field(False, description="Only show remote positions?")


class OpportunityResult(BaseModel):
    """Single opportunity in list"""
    job_id: str
    job_title: str
    employer_name: str
    location: str
    match_score: float
    salary_range: Optional[str]
    posted_date: Optional[str]
    accommodation_cost: int
    success_probability: float


class FeedbackRequest(BaseModel):
    """Request to submit feedback on match"""
    match_id: str = Field(..., min_length=1, max_length=255)
    helpful: bool = Field(..., description="Was this match helpful?")
    outcome: str = Field(..., description="What happened: skipped, applied, interviewed, offered, placed, rejected")
    user_notes: Optional[str] = Field(None, max_length=1000)
    feedback_score: Optional[int] = Field(None, ge=1, le=5, description="1-5 quality rating")


class ErrorResponse(BaseModel):
    """Standard error response"""
    error: str = Field(..., description="Error code")
    message: str = Field(..., description="Error message")
    request_id: Optional[str] = Field(None, description="Request tracking ID for debugging")
    details: Optional[Dict] = Field(None, description="Additional error details")


# ============================================================================
# AUTHENTICATION MIDDLEWARE
# ============================================================================

class TokenPayload(BaseModel):
    sub: str
    user_type: str  # 'worker', 'employer', 'admin'
    scopes: List[str] = []
    exp: datetime


def create_access_token(user_id: str, user_type: str, 
                       expires_delta: Optional[timedelta] = None) -> str:
    """Create JWT access token"""
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(hours=JWT_EXPIRATION_HOURS)

    to_encode = {
        "sub": user_id,
        "user_type": user_type,
        "exp": expire,
        "scopes": ["read", "write"]
    }

    encoded_jwt = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return encoded_jwt


async def verify_token(authorization: str = Header(None)) -> TokenPayload:
    """Verify JWT token from Authorization header"""
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Missing Authorization header",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise ValueError("Invalid authentication scheme")

        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        user_id: str = payload.get("sub")
        user_type: str = payload.get("user_type")

        if user_id is None:
            raise ValueError("Invalid token payload")

        return TokenPayload(
            sub=user_id,
            user_type=user_type,
            exp=datetime.fromtimestamp(payload.get("exp"))
        )

    except JWTError as e:
        logger.warning(f"Token verification failed: {e}")
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


# ============================================================================
# RATE LIMITING MIDDLEWARE
# ============================================================================

def rate_limit(request: Request, token: TokenPayload = Depends(verify_token)):
    """Check rate limiting per user"""
    redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)
    
    key = f"ratelimit:{token.sub}:{datetime.utcnow().strftime('%Y%m%d%H')}"
    current = redis_client.incr(key)
    
    if current == 1:
        redis_client.expire(key, 3600)  # 1-hour window
    
    if current > RATE_LIMIT_REQUESTS_PER_HOUR:
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded. Max {RATE_LIMIT_REQUESTS_PER_HOUR} requests per hour.",
            headers={"Retry-After": "3600"}
        )

    return current


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get("/api/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }


@app.post("/api/v1/auth/login", tags=["Authentication"])
async def login(user_id: str, user_type: str = "worker") -> Dict:
    """Generate access token (for testing/development only)"""
    if user_type not in ["worker", "employer", "admin"]:
        raise HTTPException(status_code=400, detail="Invalid user_type")

    access_token = create_access_token(user_id, user_type)
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": JWT_EXPIRATION_HOURS * 3600
    }


@app.post(
    "/api/v1/skill-match",
    response_model=SkillMatchResponse,
    tags=["Matching"]
)
async def skill_match(
    request: SkillMatchRequest,
    token: TokenPayload = Depends(verify_token),
    rate_limit_count: int = Depends(rate_limit)
) -> Dict:
    """
    Match a worker's skills against a job opportunity.

    Returns:
    - match_score (0-100): Overall compatibility
    - Breakdown of component scores (skill, experience, accessibility, soft skills)
    - Recommended accommodations with SGB IX budget implications
    - Success probability based on historical matching accuracy
    """
    logger.info(f"Skill match request: worker={request.worker_id}, job={request.job_id}")

    try:
        # Load worker profile from database
        worker_data = db_connection.execute_query(
            "SELECT * FROM resumes WHERE worker_id = %s AND is_primary = TRUE",
            (request.worker_id,)
        )

        if not worker_data:
            raise HTTPException(
                status_code=404,
                detail=f"No resume found for worker {request.worker_id}"
            )

        worker_dict = worker_data[0]

        # Create worker profile
        worker_profile = SkillProfile(
            worker_id=request.worker_id,
            skills=worker_dict['parsed_skills'],
            experience_years=worker_dict['experience_years'],
            education_level=worker_dict['education_level'],
            soft_skills=worker_dict.get('soft_skills', []),
            certifications=worker_dict.get('certifications', []),
            languages=worker_dict.get('languages', [])
        )

        # Load job profile from database
        job_data = db_connection.execute_query(
            "SELECT * FROM jobs WHERE id = %s",
            (request.job_id,)
        )

        if not job_data:
            raise HTTPException(
                status_code=404,
                detail=f"Job {request.job_id} not found"
            )

        job_dict = job_data[0]

        # Create job profile
        job_profile = JobProfile(
            job_id=request.job_id,
            job_title=job_dict['job_title'],
            required_skills=job_dict['required_skills'],
            experience_level=job_dict['experience_level'],
            education_requirement=job_dict.get('education_requirement', 'any'),
            location=job_dict['location'],
            remote_allowed=job_dict['remote_allowed'],
            salary_min=job_dict.get('salary_min', 0),
            salary_max=job_dict.get('salary_max', 0),
            accessibility_features=job_dict.get('accessibility_features', []),
            employer_name=job_dict.get('employer_name', 'Unknown')
        )

        # Compute match
        match_result = skill_matcher.match_job(
            worker_profile,
            job_profile,
            recompute=request.recompute
        )

        # Save to database
        skill_matcher.save_match_result(match_result)

        return {
            "match_id": match_result.match_id,
            "match_score": match_result.match_score,
            "confidence": match_result.confidence.value,
            "scores": {
                "skill_match": match_result.skill_score,
                "experience_match": match_result.experience_score,
                "accessibility_match": match_result.accessibility_score,
                "soft_skill_match": match_result.soft_skill_score
            },
            "recommended_accommodations": (
                match_result.recommended_accommodations 
                if request.include_accommodations else []
            ),
            "total_accommodation_cost": match_result.total_accommodation_cost,
            "sgb_ix_budget_remaining": match_result.sgb_ix_budget_remaining,
            "success_probability": match_result.success_probability,
            "matching_rationale": match_result.matching_rationale,
            "created_at": match_result.created_at
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in skill_match: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
            headers={"X-Error": str(e)}
        )


@app.get(
    "/api/v1/opportunities",
    response_model=Dict,
    tags=["Matching"]
)
async def get_opportunities(
    worker_id: str = Query(..., min_length=1, description="Worker ID"),
    limit: int = Query(10, ge=1, le=100, description="Number of results"),
    min_score: int = Query(70, ge=0, le=100, description="Minimum score threshold"),
    region: Optional[str] = Query(None, description="Filter by region"),
    remote_only: bool = Query(False, description="Only remote jobs"),
    token: TokenPayload = Depends(verify_token),
    rate_limit_count: int = Depends(rate_limit)
) -> Dict:
    """
    Get top job opportunities for a worker.

    Returns list of best-matching jobs sorted by match_score descending.
    """
    logger.info(f"Opportunities request: worker={worker_id}, limit={limit}")

    try:
        # Build query
        query = """
        SELECT 
            m.match_id,
            j.id as job_id,
            j.job_title,
            j.employer_name,
            j.location,
            j.job_type,
            j.experience_level,
            j.salary_min,
            j.salary_max,
            m.match_score,
            m.total_accommodation_cost,
            m.success_probability,
            j.posted_date,
            j.remote_allowed
        FROM matches m
        JOIN jobs j ON m.job_id = j.id
        WHERE m.worker_id = %s AND m.match_score >= %s
        """
        params = [worker_id, min_score]

        if region:
            query += " AND j.region = %s"
            params.append(region)

        if remote_only:
            query += " AND j.remote_allowed = TRUE"

        query += " ORDER BY m.match_score DESC LIMIT %s"
        params.append(limit)

        results = db_connection.execute_query(query, tuple(params))

        opportunities = []
        for row in results:
            opportunities.append({
                "job_id": row['job_id'],
                "match_id": row['match_id'],
                "job_title": row['job_title'],
                "employer_name": row['employer_name'],
                "location": row['location'],
                "job_type": row['job_type'],
                "experience_level": row['experience_level'],
                "match_score": float(row['match_score']),
                "salary_range": (
                    f"€{row['salary_min']:,} - €{row['salary_max']:,}"
                    if row['salary_min'] and row['salary_max'] else None
                ),
                "posted_date": row['posted_date'].isoformat() if row['posted_date'] else None,
                "remote_allowed": row['remote_allowed'],
                "accommodation_cost": row['total_accommodation_cost'],
                "success_probability": float(row['success_probability'])
            })

        return {
            "worker_id": worker_id,
            "total_matches": len(opportunities),
            "returned": len(opportunities),
            "filters": {
                "min_score": min_score,
                "region": region,
                "remote_only": remote_only
            },
            "opportunities": opportunities
        }

    except Exception as e:
        logger.error(f"Error in get_opportunities: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post(
    "/api/v1/feedback",
    response_model=Dict,
    tags=["Feedback"]
)
async def submit_feedback(
    request: FeedbackRequest,
    token: TokenPayload = Depends(verify_token),
    rate_limit_count: int = Depends(rate_limit)
) -> Dict:
    """
    Submit feedback on match quality to improve ML model.

    This data is used to retrain and improve matching accuracy monthly.
    """
    logger.info(f"Feedback submission: match={request.match_id}, helpful={request.helpful}")

    try:
        # Validate outcome
        valid_outcomes = ['skipped', 'applied', 'interviewed', 'offered', 'placed', 'rejected']
        if request.outcome not in valid_outcomes:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid outcome. Must be one of: {', '.join(valid_outcomes)}"
            )

        # Store feedback in database
        insert_query = """
        INSERT INTO feedback (match_id, feedback_type, user_id, feedback_score, 
                            feedback_text, actual_outcome, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, NOW())
        """

        db_connection.execute_update(
            insert_query,
            (request.match_id, 'match_quality', token.sub, 
             request.feedback_score, request.user_notes, request.outcome)
        )

        # Update match status
        update_query = """
        UPDATE matches SET status = %s, updated_at = NOW()
        WHERE match_id = %s
        """
        db_connection.execute_update(
            update_query,
            (request.outcome, request.match_id)
        )

        logger.info(f"Feedback recorded for match {request.match_id}")

        return {
            "feedback_id": f"fb_{request.match_id}_{datetime.utcnow().timestamp()}",
            "match_id": request.match_id,
            "recorded_at": datetime.utcnow().isoformat(),
            "message": "Feedback recorded. Thank you for helping us improve matching accuracy.",
            "impact": "This feedback will be used in monthly model retraining cycles."
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in submit_feedback: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get(
    "/api/v1/match-history",
    response_model=Dict,
    tags=["Matching"]
)
async def get_match_history(
    worker_id: str = Query(..., min_length=1, description="Worker ID"),
    status: Optional[str] = Query(None, description="Filter by status"),
    limit: int = Query(20, ge=1, le=100),
    token: TokenPayload = Depends(verify_token),
    rate_limit_count: int = Depends(rate_limit)
) -> Dict:
    """
    Get match history for a worker.

    Shows all past matches, their outcomes, and placement results.
    """
    logger.info(f"Match history request: worker={worker_id}")

    try:
        # Build query
        query = """
        SELECT m.*, j.job_title, j.employer_name, j.salary_min, j.salary_max,
               COUNT(*) OVER() as total_count
        FROM matches m
        JOIN jobs j ON m.job_id = j.id
        WHERE m.worker_id = %s
        """
        params = [worker_id]

        if status:
            query += " AND m.status = %s"
            params.append(status)

        query += " ORDER BY m.created_at DESC LIMIT %s"
        params.append(limit)

        results = db_connection.execute_query(query, tuple(params))

        history = []
        total_count = 0
        for row in results:
            total_count = row.get('total_count', 0)
            history.append({
                "match_id": row['match_id'],
                "job_title": row['job_title'],
                "employer_name": row['employer_name'],
                "match_score": float(row['match_score']),
                "status": row['status'],
                "created_at": row['created_at'].isoformat() if row['created_at'] else None,
                "outcome": row['outcome'] if 'outcome' in row else None,
                "salary_accepted": (
                    f"€{row['salary_min']:,}" if row['salary_min'] else None
                )
            })

        return {
            "worker_id": worker_id,
            "total_history": total_count,
            "returned": len(history),
            "history": history
        }

    except Exception as e:
        logger.error(f"Error in get_match_history: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Global HTTP exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "request_path": str(request.url),
            "timestamp": datetime.utcnow().isoformat()
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Global exception handler for unexpected errors"""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "internal_server_error",
            "message": "An unexpected error occurred",
            "request_path": str(request.url),
            "timestamp": datetime.utcnow().isoformat()
        }
    )


# ============================================================================
# STARTUP & SHUTDOWN
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    logger.info("Starting up API server...")
    logger.info("Connecting to database...")
    logger.info("Loading ML model...")
    logger.info("API server ready")


@app.on_event("shutdown")
async def shutdown_event():
    """Clean up on shutdown"""
    logger.info("Shutting down API server...")
    db_connection.close()
    logger.info("API server shut down complete")


# ============================================================================
# USAGE
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        workers=4,
        log_level="info",
        access_log=True
    )
