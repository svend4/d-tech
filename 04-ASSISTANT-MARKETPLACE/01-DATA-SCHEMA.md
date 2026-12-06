# Module 04: Assistant Marketplace – Data Schema & Integration
## Comprehensive Data Model for Disability Employment Assistants

**Version:** 1.0  
**Status:** Specification  
**Last Updated:** December 2024  
**Classification:** Confidential – Investor Use

---

## 1. Executive Summary

The Assistant Marketplace module manages the data infrastructure for connecting disabled employees (Schwerbehinderte) with trained personal assistants (Persönliche Assistenten) under the SGB IX (German Social Welfare Code – Part IX) personal budget framework. This document defines the complete data schema, integrations with benefit tracking systems, and GDPR compliance for health-sensitive data.

**Key Data Entities:**
- 480,000+ potential disabled workers across Germany
- 15,000–25,000 available trained assistants
- 8,000–12,000 expected active monthly marketplace users
- €480–600M annual potential marketplace volume

---

## 2. Assistant Profile Data Model

### 2.1 Core Assistant Record Structure

```json
{
  "assistant_id": "AS-BER-2024-001847",
  "personal_info": {
    "first_name": "Maria",
    "last_name": "Müller",
    "date_of_birth": "1987-05-14",
    "phone": "+49-30-XXXX-XXXX",
    "email": "m.mueller@example.de",
    "language_primary": "de",
    "languages_spoken": ["de", "en", "pl"],
    "address": {
      "street": "Kantstrasse 42",
      "city": "Berlin",
      "postal_code": "10625",
      "state": "BE",
      "country": "DE",
      "coordinates": {"lat": 52.5042, "lon": 13.3245}
    }
  },
  "professional_info": {
    "registration_date": "2023-03-15",
    "registration_number": "DAAASP-20230315-BER001",
    "employment_status": "self_employed", // "employed", "self_employed", "volunteer"
    "tax_id": "XXXXXXXXXXXXXXX",
    "insurance": {
      "type": "Unfallversicherung", // Employer's liability insurance
      "provider": "AOK Bayern",
      "policy_number": "1234567890",
      "coverage_amount_eur": 2000000,
      "valid_from": "2023-01-01",
      "valid_until": "2024-12-31",
      "verified": true,
      "verification_date": "2023-02-28"
    }
  },
  "qualifications": {
    "education": [
      {
        "type": "vocational_training",
        "title": "Fachkraft für Personenbegleitung",
        "issuing_institution": "Bundesarbeitsgemeinschaft Werkstätten für Menschen mit Behinderung",
        "completion_date": "2015-06-30",
        "certification_number": "BAG-2015-98765",
        "verified": true,
        "verification_date": "2023-02-28"
      },
      {
        "type": "course",
        "title": "Erste Hilfe und Notfallerkennung",
        "issuing_institution": "Deutsches Rotes Kreuz",
        "completion_date": "2023-10-15",
        "certification_number": "DRK-AUS-2023-04789",
        "valid_until": "2025-10-14",
        "verified": true
      }
    ],
    "certifications": [
      {
        "name": "SGB IX Counselor Certification",
        "issuing_body": "EUTB Accreditation",
        "issue_date": "2022-09-01",
        "expiry_date": "2026-08-31",
        "credential_id": "EUTB-2022-001847"
      },
      {
        "name": "Datenschutz und Datensicherheit im Pflegesektor",
        "issuing_body": "TÜV Süd",
        "issue_date": "2023-05-10",
        "expiry_date": "2026-05-09",
        "credential_id": "TUV-2023-45821"
      }
    ],
    "experience_years": 8,
    "industry_experience": ["disability_services", "elderly_care", "workplace_accommodation"],
    "specialization_flags": {
      "mobility_assistance": true,
      "cognitive_disability_support": false,
      "sensory_disability_support": false,
      "mental_health_support": true,
      "communication_support": true,
      "job_coaching": false,
      "workplace_transport": true,
      "document_management": false
    }
  },
  "background_check": {
    "status": "cleared", // "pending", "cleared", "review_required", "failed", "expired"
    "check_type": "erweiterte_führungszeugnis",
    "checked_by": "Bundeszentralregister",
    "check_date": "2023-02-15",
    "valid_until": "2026-02-14",
    "result_summary": "No criminal records, fit for employment with vulnerable populations",
    "police_clearance_number": "BZR-2023-98765",
    "references_verified": 3,
    "reference_sources": [
      "Arbeiterwohlfahrt (AWO) Berlin",
      "Previous employer: Johanniter-Unfall-Hilfe",
      "Personal reference: Dr. Thomas König"
    ]
  },
  "rating_and_reputation": {
    "average_rating": 4.7,
    "total_reviews": 42,
    "rating_breakdown": {
      "reliability": 4.8,
      "communication": 4.6,
      "professionalism": 4.9,
      "accessibility_awareness": 4.5
    },
    "incident_history": {
      "total_incidents": 1,
      "last_incident": "2023-08-20",
      "incidents": [
        {
          "date": "2023-08-20",
          "type": "minor_schedule_conflict",
          "severity": "low",
          "resolution": "resolved_amicably",
          "details": "Scheduled absence not communicated 24 hours in advance"
        }
      ]
    }
  },
  "availability": {
    "weekly_hours_available": 20,
    "hours_per_week": [
      {"day": "Monday", "start": "08:00", "end": "12:00"},
      {"day": "Tuesday", "start": "14:00", "end": "18:00"},
      {"day": "Wednesday", "start": "08:00", "end": "17:00"},
      {"day": "Thursday", "start": "08:00", "end": "12:00"},
      {"day": "Friday", "start": "13:00", "end": "17:00"}
    ],
    "current_assignments": 2,
    "max_concurrent_clients": 4,
    "geographic_service_area": ["Berlin-Mitte", "Berlin-Prenzlauer-Berg", "Berlin-Charlottenburg"],
    "max_travel_distance_km": 15
  },
  "compensation_preferences": {
    "hourly_rate_eur": 18.50,
    "rate_type": "hourly", // "hourly", "daily", "flat_fee"
    "rate_negotiable": false,
    "payment_method": "bank_transfer",
    "bank_details": {
      "account_holder": "Maria Müller",
      "iban": "DEXXXXXXXXXXXXXXXXXXXX",
      "bic": "DEUTDEDEXXX",
      "bank_name": "Deutsche Bank AG"
    },
    "tax_billing_method": "invoice_per_assignment", // "invoice_per_assignment", "monthly_invoice"
    "currency": "EUR"
  },
  "data_protection": {
    "gdpr_consent": true,
    "consent_date": "2023-03-15",
    "gdpr_article_9_processing": true,
    "health_data_access_level": "restricted", // "restricted", "standard", "extended"
    "data_retention_opt_in": true,
    "marketing_opt_in": false,
    "communication_preferences": ["email", "phone"]
  },
  "status": "active", // "active", "inactive", "suspended", "archived"
  "last_activity": "2024-12-01T14:30:00Z",
  "metadata": {
    "created_at": "2023-03-15T10:15:00Z",
    "updated_at": "2024-11-25T16:45:00Z",
    "created_by": "system",
    "updated_by": "system"
  }
}
```

---

## 3. Disabled Employee Profile Data Model

### 3.1 Core Employee Record

```json
{
  "employee_id": "EMP-MUN-2024-004521",
  "personal_info": {
    "first_name": "Klaus",
    "last_name": "Weber",
    "date_of_birth": "1972-11-28",
    "phone": "+49-89-XXXX-XXXX",
    "email": "k.weber@employer.de",
    "language_primary": "de",
    "address": {
      "street": "Ludwigstrasse 15",
      "city": "Munich",
      "postal_code": "80539",
      "state": "BY",
      "country": "DE",
      "coordinates": {"lat": 48.1486, "lon": 11.5781}
    },
    "emergency_contact": {
      "name": "Petra Weber",
      "relationship": "spouse",
      "phone": "+49-89-YYYY-YYYY"
    }
  },
  "disability_info": {
    "disability_type": "mobility_impairment", // "mobility", "visual", "hearing", "cognitive", "mental_health", "multiple"
    "severity_level": "moderate", // "mild", "moderate", "severe", "profound"
    "sbg_ix_status": "sbg_ix_verified", // "sbg_ix_verified", "pending_verification", "not_eligible"
    "disability_id": "GdB_50",
    "sbg_ix_documentation": {
      "issued_by": "Versorgungsamt Bayern",
      "issue_date": "2020-06-15",
      "valid_until": "2027-06-14",
      "degree_of_disability_percent": 50,
      "merkzeichen": ["G", "B"],
      "document_number": "VA-BY-2020-98765"
    },
    "disability_description": "Post-stroke mobility limitation affecting right side; requires mobility assistance for transfers and workplace navigation",
    "secondary_disabilities": ["fatigue", "speech_difficulty_minor"],
    "mobility_aids": ["motorized_wheelchair", "walking_cane"],
    "communication_needs": ["verbal", "email", "written"],
    "cognitive_support_needs": ["task_prioritization", "time_management"],
    "emotional_support_needs": false
  },
  "employment_info": {
    "employer_id": "EMP-REG-2024-001234",
    "employer_name": "Siemens AG, Munich Manufacturing",
    "job_title": "Project Coordinator",
    "employment_start_date": "2010-03-01",
    "employment_type": "full_time", // "full_time", "part_time", "temporary"
    "work_hours_per_week": 40,
    "work_schedule": {
      "monday_friday_start": "08:00",
      "monday_friday_end": "17:00",
      "lunch_break_start": "12:00",
      "lunch_break_end": "13:00"
    },
    "workplace_location": {
      "street": "Zemeticsstrasse 160",
      "city": "Munich",
      "postal_code": "81673",
      "state": "BY",
      "country": "DE",
      "accessibility_rating": "accessible", // "accessible", "partial_accessible", "not_accessible"
      "coordinates": {"lat": 48.1234, "lon": 11.6543}
    },
    "workplace_accessibility": {
      "elevator_access": true,
      "wheelchair_ramp": true,
      "accessible_restroom": true,
      "accessible_parking": true,
      "accessible_cafeteria": true,
      "quiet_rest_area": false,
      "mobility_restrictions": "Cannot access third floor via stairs; must use elevator"
    }
  },
  "assistance_needs": {
    "support_category": "workplace_accommodation", // "workplace_accommodation", "vocational", "social_integration", "general_life"
    "primary_support_needs": [
      {
        "need_id": "NEED-001",
        "type": "mobility_transfer",
        "description": "Assistance with transfers from wheelchair to desk chair, vehicle, and during meetings",
        "frequency": "daily",
        "daily_hours_required": 2.5,
        "weekly_hours_required": 12.5,
        "complexity_level": "high", // "low", "medium", "high"
        "time_sensitivity": "morning_and_afternoon", // "morning_only", "afternoon_only", "throughout_day", "on_demand"
        "critical_times": ["08:00-09:30", "12:00-13:30", "16:30-17:00"]
      },
      {
        "need_id": "NEED-002",
        "type": "workplace_navigation",
        "description": "Guidance for navigating between office, meeting rooms, and common areas",
        "frequency": "daily",
        "daily_hours_required": 1.0,
        "weekly_hours_required": 5.0,
        "complexity_level": "medium"
      },
      {
        "need_id": "NEED-003",
        "type": "task_support",
        "description": "Administrative support: organizing files, preparing presentation materials, documentation",
        "frequency": "daily",
        "daily_hours_required": 1.5,
        "weekly_hours_required": 7.5,
        "complexity_level": "medium"
      }
    ],
    "total_weekly_hours_required": 25.0,
    "total_monthly_hours_required": 100,
    "specialty_requirements": {
      "must_have_certifications": ["Fachkraft_für_Personenbegleitung"],
      "must_have_experience": ["mobility_assistance", "workplace_accommodation"],
      "language_requirement": "german_fluent",
      "other_requirements": "Must be comfortable working in manufacturing environment, understand confidentiality, tech-savvy"
    },
    "workplace_skills": {
      "computer_literacy": "high",
      "office_software": ["MS_Office", "SAP"],
      "manufacturing_knowledge_helpful": true,
      "secrecy_agreement_required": true
    }
  },
  "personal_budget_info": {
    "sgb_ix_budget_id": "BUDGET-MUN-2024-004521",
    "budget_type": "persönlicher_budget", // "persönlicher_budget", "sachleistung", "kostenerstattung"
    "total_annual_budget_eur": 32500,
    "monthly_budget_eur": 2708,
    "budget_start_date": "2024-01-01",
    "budget_end_date": "2024-12-31",
    "funding_source": "Agentur für Arbeit", // "Agentur für Arbeit", "Rentenversicherung", "Unfallversicherung"
    "budget_allocation": {
      "assistant_services": 24000,
      "job_coaching": 5000,
      "workplace_accessibility_modifications": 3500
    },
    "budget_tracking": {
      "ytd_spent": 18240,
      "ytd_budget": 20310,
      "remaining": 12260,
      "forecast_remaining": "sufficient"
    },
    "approved_service_provider_list": [
      "Independent assistants (certified)",
      "Arbeiterwohlfahrt (AWO) Services",
      "Johanniter-Unfall-Hilfe"
    ],
    "budget_manager": {
      "type": "agency", // "individual", "agency", "legal_guardian"
      "name": "Budgetassistance München GmbH",
      "contact": "support@budgetassist-muc.de",
      "phone": "+49-89-XXXX-XXXX"
    }
  },
  "preferences_and_requirements": {
    "assistant_gender_preference": "no_preference", // "no_preference", "male", "female"
    "assistant_age_range_preference": null,
    "assistant_language_requirements": ["german", "english_helpful"],
    "maximum_acceptable_response_time_hours": 24,
    "reliability_standards": "high", // "standard", "high", "critical"
    "preferred_matching_criteria": {
      "experience_in_manufacturing": true,
      "mobility_assistance_expertise": true,
      "task_organization_skills": true,
      "reliability_proven_ratings_minimum": 4.5
    },
    "workplace_schedule_flexibility": "moderate", // "low", "moderate", "high"
    "maximum_distance_km": 25,
    "communication_style_preference": "professional", // "professional", "friendly", "flexible"
    "schedule_stability_required": true
  },
  "data_protection": {
    "gdpr_consent": true,
    "gdpr_article_9_processing": true,
    "health_data_sharing_consent": true,
    "employer_notification_consent": true,
    "marketing_opt_in": false,
    "communication_preferences": ["email", "phone"]
  },
  "status": "active", // "active", "inactive", "on_leave", "archived"
  "last_activity": "2024-12-02T09:15:00Z",
  "metadata": {
    "created_at": "2024-01-10T14:30:00Z",
    "updated_at": "2024-11-28T11:45:00Z",
    "created_by": "system",
    "updated_by": "employee_self_service"
  }
}
```

---

## 4. Job/Task Requirements Schema

### 4.1 Matching Request & Task Definition

```json
{
  "matching_request_id": "MR-MUN-2024-001847",
  "employee_id": "EMP-MUN-2024-004521",
  "request_date": "2024-11-15T10:00:00Z",
  "request_status": "open", // "open", "matched", "in_progress", "completed", "cancelled"
  "urgency_level": "standard", // "low", "standard", "urgent", "emergency"
  "job_requirements": {
    "support_category": "workplace_accommodation",
    "tasks": [
      {
        "task_id": "TASK-001-MOBILITY",
        "task_name": "Morning Mobility Assistance",
        "task_description": "Assist with morning wheelchair transfers: vehicle to desk, personal hygiene support",
        "required_skills": ["mobility_assistance", "physical_fitness"],
        "required_certifications": ["Fachkraft_für_Personenbegleitung", "first_aid"],
        "complexity_level": "high",
        "physical_demands": "moderate", // "none", "low", "moderate", "high", "very_high"
        "cognitive_demands": "low",
        "emotional_demands": "low",
        "scheduled_frequency": "daily",
        "scheduled_start_time": "07:30",
        "scheduled_end_time": "09:00",
        "hours_per_session": 1.5,
        "weekly_frequency": 5,
        "critical_hours": true,
        "flexibility_allowed": "minimal"
      },
      {
        "task_id": "TASK-002-ADMIN",
        "task_name": "Administrative Task Support",
        "task_description": "File organization, document preparation, meeting materials, email management",
        "required_skills": ["task_organization", "computer_literacy", "office_software"],
        "required_certifications": [],
        "complexity_level": "medium",
        "physical_demands": "none",
        "cognitive_demands": "medium",
        "emotional_demands": "low",
        "scheduled_frequency": "daily",
        "scheduled_start_time": "09:30",
        "scheduled_end_time": "11:00",
        "hours_per_session": 1.5,
        "weekly_frequency": 5,
        "critical_hours": false,
        "flexibility_allowed": "moderate"
      }
    ],
    "total_weekly_hours": 25,
    "total_monthly_hours": 100,
    "work_location_requirement": "on_site_only", // "on_site_only", "hybrid", "remote_capable"
    "workplace_location_coordinates": {"lat": 48.1234, "lon": 11.6543},
    "geographic_constraints": ["Munich_metro", "max_25km_distance"],
    "schedule_type": "fixed", // "fixed", "flexible", "as_needed"
    "schedule_examples": [
      "08:00-17:00 Monday-Friday with 1-hour lunch break",
      "Flexible within workday hours for ad-hoc support"
    ],
    "language_requirement": "german_fluent",
    "secrecy_or_compliance": {
      "nda_required": true,
      "nda_type": "confidentiality_agreement_manufacturing",
      "background_check_required": true,
      "background_check_level": "standard"
    },
    "workplace_cultural_requirements": "Professional manufacturing environment; punctuality critical; independent judgment required"
  },
  "quality_standards": {
    "minimum_assistant_rating": 4.5,
    "reliability_requirement": "high",
    "experience_minimum_years": 3,
    "incident_history_requirement": "clean_or_minor_only",
    "references_required": 2,
    "trial_period_hours": 20
  },
  "budget_allocation": {
    "employee_budget_id": "BUDGET-MUN-2024-004521",
    "hours_to_be_covered": 100,
    "budget_per_hour": 25.00,
    "total_budget_allocated": 2500,
    "budget_frequency": "monthly",
    "funding_source": "SGB IX Personal Budget"
  },
  "special_instructions": "Employee has had successful assistants in past; prefer continuity if possible. Manufacturing setting requires discretion and professionalism.",
  "employer_requirements": {
    "employer_notification_required": true,
    "employer_name": "Siemens AG, Munich Manufacturing",
    "employer_liaison": "HR Department",
    "employer_approval_required": false,
    "workplace_access_requirements": "Security badge, orientation"
  },
  "metadata": {
    "created_at": "2024-11-15T10:00:00Z",
    "updated_at": "2024-11-15T10:00:00Z",
    "platform_version": "1.0",
    "region": "Bavaria"
  }
}
```

---

## 5. Database Schema (PostgreSQL Implementation)

### 5.1 Core Tables

```sql
-- Assistants Table
CREATE TABLE assistants (
    assistant_id VARCHAR(50) PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    registration_number VARCHAR(50) UNIQUE NOT NULL,
    employment_status VARCHAR(50) NOT NULL,
    tax_id VARCHAR(50) UNIQUE,
    hourly_rate_eur DECIMAL(10, 2),
    rate_negotiable BOOLEAN DEFAULT FALSE,
    weekly_hours_available INT,
    current_assignments INT DEFAULT 0,
    max_concurrent_clients INT,
    geographic_service_area TEXT[] DEFAULT ARRAY[]::TEXT[],
    max_travel_distance_km INT,
    average_rating DECIMAL(3, 2),
    total_reviews INT DEFAULT 0,
    incident_count INT DEFAULT 0,
    status VARCHAR(50) DEFAULT 'active',
    last_activity TIMESTAMP,
    gdpr_consent BOOLEAN NOT NULL,
    health_data_access_level VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT rating_valid CHECK (average_rating >= 1 AND average_rating <= 5)
);

-- Qualifications/Certifications Table
CREATE TABLE assistant_qualifications (
    qualification_id VARCHAR(50) PRIMARY KEY,
    assistant_id VARCHAR(50) NOT NULL REFERENCES assistants(assistant_id) ON DELETE CASCADE,
    qualification_type VARCHAR(100) NOT NULL,
    title VARCHAR(255) NOT NULL,
    issuing_institution VARCHAR(255),
    completion_date DATE,
    certification_number VARCHAR(100),
    expiry_date DATE,
    verified BOOLEAN DEFAULT FALSE,
    verification_date TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Background Checks Table
CREATE TABLE background_checks (
    check_id VARCHAR(50) PRIMARY KEY,
    assistant_id VARCHAR(50) UNIQUE NOT NULL REFERENCES assistants(assistant_id) ON DELETE CASCADE,
    check_type VARCHAR(100) NOT NULL,
    checked_by VARCHAR(255) NOT NULL,
    check_date DATE NOT NULL,
    valid_until DATE NOT NULL,
    status VARCHAR(50) NOT NULL,
    result_summary TEXT,
    police_clearance_number VARCHAR(100),
    references_verified INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Employees Table
CREATE TABLE employees (
    employee_id VARCHAR(50) PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    employer_id VARCHAR(50),
    job_title VARCHAR(255),
    employment_start_date DATE,
    employment_type VARCHAR(50),
    work_hours_per_week INT,
    disability_type VARCHAR(100),
    disability_severity VARCHAR(50),
    sbg_ix_status VARCHAR(50),
    disability_id VARCHAR(50),
    total_weekly_assistance_hours DECIMAL(10, 2),
    assistance_needs TEXT[] DEFAULT ARRAY[]::TEXT[],
    total_monthly_budget_eur DECIMAL(12, 2),
    budget_ytd_spent DECIMAL(12, 2) DEFAULT 0,
    status VARCHAR(50) DEFAULT 'active',
    last_activity TIMESTAMP,
    gdpr_consent BOOLEAN NOT NULL,
    health_data_sharing_consent BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- SGB IX Budget Table
CREATE TABLE sgb_ix_budgets (
    budget_id VARCHAR(50) PRIMARY KEY,
    employee_id VARCHAR(50) UNIQUE NOT NULL REFERENCES employees(employee_id) ON DELETE CASCADE,
    budget_type VARCHAR(50) NOT NULL,
    total_annual_budget_eur DECIMAL(12, 2) NOT NULL,
    monthly_budget_eur DECIMAL(12, 2) NOT NULL,
    budget_start_date DATE NOT NULL,
    budget_end_date DATE NOT NULL,
    funding_source VARCHAR(100) NOT NULL,
    budget_allocation JSONB,
    ytd_spent DECIMAL(12, 2) DEFAULT 0,
    ytd_budget DECIMAL(12, 2),
    remaining_budget DECIMAL(12, 2),
    budget_manager_type VARCHAR(50),
    budget_manager_name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Matching Requests Table
CREATE TABLE matching_requests (
    matching_request_id VARCHAR(50) PRIMARY KEY,
    employee_id VARCHAR(50) NOT NULL REFERENCES employees(employee_id) ON DELETE CASCADE,
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    request_status VARCHAR(50) NOT NULL,
    urgency_level VARCHAR(50),
    total_weekly_hours DECIMAL(10, 2),
    total_monthly_hours INT,
    minimum_assistant_rating DECIMAL(3, 2),
    minimum_experience_years INT,
    language_requirement VARCHAR(100),
    geographic_constraint TEXT[] DEFAULT ARRAY[]::TEXT[],
    max_distance_km INT,
    schedule_type VARCHAR(50),
    nda_required BOOLEAN,
    background_check_required BOOLEAN,
    workplace_location POINT,
    special_instructions TEXT,
    budget_allocated_eur DECIMAL(12, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Matching Results Table (Algorithm Output)
CREATE TABLE matching_results (
    matching_result_id VARCHAR(50) PRIMARY KEY,
    matching_request_id VARCHAR(50) NOT NULL REFERENCES matching_requests(matching_request_id) ON DELETE CASCADE,
    assistant_id VARCHAR(50) NOT NULL REFERENCES assistants(assistant_id) ON DELETE CASCADE,
    match_score DECIMAL(5, 2),
    match_score_breakdown JSONB,
    score_components JSON NOT NULL,
    match_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    match_status VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_match UNIQUE(matching_request_id, assistant_id)
);

-- Assignments Table (Actual Engagements)
CREATE TABLE assignments (
    assignment_id VARCHAR(50) PRIMARY KEY,
    matching_request_id VARCHAR(50) REFERENCES matching_requests(matching_request_id),
    employee_id VARCHAR(50) NOT NULL REFERENCES employees(employee_id) ON DELETE CASCADE,
    assistant_id VARCHAR(50) NOT NULL REFERENCES assistants(assistant_id) ON DELETE CASCADE,
    assignment_start_date DATE NOT NULL,
    assignment_end_date DATE,
    weekly_hours DECIMAL(10, 2),
    hourly_rate_eur DECIMAL(10, 2),
    total_contract_value_eur DECIMAL(12, 2),
    assignment_status VARCHAR(50) DEFAULT 'active',
    tasks_assigned TEXT[],
    performance_rating DECIMAL(3, 2),
    employee_satisfaction DECIMAL(3, 2),
    assistant_satisfaction DECIMAL(3, 2),
    incident_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Invoicing Table (Payment Processing)
CREATE TABLE invoices (
    invoice_id VARCHAR(50) PRIMARY KEY,
    assignment_id VARCHAR(50) NOT NULL REFERENCES assignments(assignment_id),
    assistant_id VARCHAR(50) NOT NULL REFERENCES assistants(assistant_id),
    employee_id VARCHAR(50) NOT NULL REFERENCES employees(employee_id),
    invoice_date DATE NOT NULL,
    invoice_period_start DATE NOT NULL,
    invoice_period_end DATE NOT NULL,
    hours_worked DECIMAL(10, 2),
    hourly_rate_eur DECIMAL(10, 2),
    total_amount_eur DECIMAL(12, 2),
    platform_commission_eur DECIMAL(12, 2),
    platform_commission_percent DECIMAL(5, 2),
    assistant_payment_eur DECIMAL(12, 2),
    invoice_status VARCHAR(50),
    payment_method VARCHAR(50),
    payment_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reviews & Ratings Table
CREATE TABLE reviews_ratings (
    review_id VARCHAR(50) PRIMARY KEY,
    assignment_id VARCHAR(50) NOT NULL REFERENCES assignments(assignment_id),
    reviewer_type VARCHAR(50), -- 'employee' or 'assistant'
    reviewer_id VARCHAR(50),
    reviewee_id VARCHAR(50),
    rating INT,
    rating_category VARCHAR(100),
    review_text TEXT,
    review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_public BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create Indexes
CREATE INDEX idx_assistants_status ON assistants(status);
CREATE INDEX idx_assistants_service_area ON assistants USING GIN(geographic_service_area);
CREATE INDEX idx_employees_disability ON employees(disability_type);
CREATE INDEX idx_employees_status ON employees(status);
CREATE INDEX idx_matching_requests_status ON matching_requests(request_status);
CREATE INDEX idx_assignments_status ON assignments(assignment_status);
CREATE INDEX idx_assignments_dates ON assignments(assignment_start_date, assignment_end_date);
CREATE INDEX idx_invoices_status ON invoices(invoice_status);
CREATE INDEX idx_matching_results_score ON matching_results(match_score DESC);
```

---

## 6. SGB IX Integration Layer

### 6.1 Budget Tracking & Validation

```json
{
  "sgb_ix_integration": {
    "budget_verification_process": {
      "step_1_eligibility_check": {
        "verify_sbg_ix_documentation": true,
        "verify_degree_of_disability": "50 to 100 percent GdB",
        "verify_funding_source": ["Agentur_für_Arbeit", "Deutsche_Rentenversicherung", "Unfallversicherung"],
        "verify_budget_period": "annually_or_as_approved"
      },
      "step_2_budget_allocation_validation": {
        "total_eligible_annual_budget": "€24,000 to €60,000",
        "workplace_accommodation_subcategory": "€18,000 to €48,000",
        "allocation_requires_approval_from": "Budgetberatungsstelle or Träger",
        "allocation_documentation_format": "Bewilligungsbescheid"
      },
      "step_3_service_provider_validation": {
        "approved_provider_registry_integration": true,
        "provider_registration_requirement": "Must be registered or approved by relevant Träger",
        "independent_assistant_eligibility": true,
        "provider_insurance_requirement": "Haftpflichtversicherung mandatory",
        "qualification_minimum": "Fachkraft für Personenbegleitung recommended"
      },
      "step_4_payment_flow": {
        "payment_model": "Direct payment to assistant (Direktzahler model)",
        "payment_responsibility": "Employee as budget holder; platform facilitates",
        "reimbursement_timing": "Monthly or quarterly to assistant",
        "platform_role": "Invoice facilitator and payment processor"
      }
    },
    "data_exchange_format": {
      "interface_standard": "BAS-Schema (Budget Assisted Services)",
      "data_fields_exchanged": [
        "employee_id",
        "budget_id",
        "budget_period",
        "total_allocated_eur",
        "ytd_spent_eur",
        "remaining_balance_eur",
        "assignment_id",
        "assistant_id",
        "hours_worked",
        "amount_paid"
      ],
      "exchange_frequency": "Real-time and monthly reconciliation",
      "api_endpoint": "/api/v1/sgb-ix/budget-sync",
      "authentication": "OAuth2 with Träger certification"
    },
    "regulatory_compliance_checks": {
      "ongoing_budget_monitoring": {
        "monthly_spending_vs_budget": "Alert if >80% monthly quota used",
        "annual_budget_tracking": "Prevent overspend; flag if remaining <€100",
        "cost_reasonableness": "Verify hourly rates within regional norms (€15-€28/hour typical)",
        "documentation_completeness": "Invoice + timesheet + assignment details mandatory"
      },
      "prohibited_activities": {
        "cannot_fund_self_employment_setup": true,
        "cannot_fund_equipment_repairs": true,
        "cannot_duplicate_benefits": "Cannot overlap with Sachleistung from same Träger",
        "cannot_pay_family_members": "Unless documented and approved per law"
      },
      "data_protection_in_budget_reporting": {
        "pii_minimization": "No full SSN, only budget ID and anonymized hours",
        "audit_trail_requirement": "All transactions logged with timestamp, operator, amount",
        "right_to_access": "Employee can access full budget history 24/7",
        "right_to_rectification": "Employee can flag errors; resolution SLA 5 business days"
      }
    }
  }
}
```

---

## 7. GDPR & Data Protection (Article 9 Health Data)

### 7.1 Privacy Model & Consent Management

```json
{
  "data_protection_framework": {
    "legal_basis": {
      "gdpr_article_9_processing": "Special category data (health/disability information)",
      "explicit_legal_basis": [
        "GDPR Article 9(2)(b): Employment law obligations (German Schwerbehindertengesetz, SGB IX)",
        "GDPR Article 9(2)(h): Health purposes for employment accommodation",
        "German Federal Data Protection Act (BDSG): Section 22 (employment context)"
      ],
      "legitimate_purposes": [
        "Workplace accommodation and assistive support",
        "Matching disabled employees with suitable assistants",
        "Budget management under SGB IX",
        "Quality and safety monitoring",
        "Legal compliance and audit trails"
      ]
    },
    "consent_management": {
      "gdpr_article_9_explicit_consent": {
        "required_for": "Processing of health/disability data, sharing with assistant",
        "consent_text_german": "Ich erkläre mich einverstanden, dass meine Angaben zur Behinderung und Unterstützungsbedarf an einen Persönlichen Assistenten weitergegeben und für die Vermittlung und Unterstützung verwendet werden.",
        "consent_text_english": "I consent to sharing my disability and support needs information with a personal assistant for the purpose of matching and workplace accommodation.",
        "withdrawal_mechanism": "One-click withdrawal via account settings; takes effect within 24 hours",
        "withdrawal_consequences": "Cannot use platform after withdrawal; existing data retained for 90 days then deleted",
        "consent_audit_log": "Logged with timestamp, user confirmation, digital signature"
      },
      "communication_preferences": {
        "email_communications": "Opt-in for platform updates, job matches",
        "phone_notifications": "Opt-in for urgent issues only",
        "marketing_materials": "Explicit opt-in required; default is opt-out",
        "third_party_sharing": "Opt-in required; never shared without explicit consent"
      }
    },
    "data_categories_and_minimization": {
      "essential_data_collected": {
        "employee": [
          "Name, contact info, job title",
          "Disability type, severity, GdB percentage",
          "Specific assistance needs (description)",
          "Work schedule and location",
          "Budget information (total, not detailed spending)"
        ],
        "assistant": [
          "Name, contact info, certifications",
          "Background check status (cleared/not cleared only)",
          "Specialization area (not detailed health info)",
          "Availability and geographic service area"
        ]
      },
      "optional_data_collected": {
        "employee": [
          "Medical history details (only if relevant to assistance)",
          "Previous assistant matches (for continuity)"
        ],
        "assistant": [
          "Previous client feedback (with consent)",
          "Detailed experience descriptions"
        ]
      },
      "data_not_collected": [
        "Genetic data",
        "Biometric data for identification",
        "Full medical diagnoses (only functional impact)",
        "Sensitive personal circumstances beyond job relevance",
        "Financial data beyond budget allocation"
      ]
    },
    "data_access_controls": {
      "employee_visibility": {
        "can_access_own": [
          "Profile information",
          "Assistance needs description",
          "Budget status and spending history",
          "Assigned assistants (name, qualifications, ratings)",
          "Assignment history and invoices"
        ],
        "cannot_access": [
          "Full background check details of assistants (privacy)",
          "Other employees' information",
          "Platform pricing/commission data"
        ]
      },
      "assistant_visibility": {
        "can_access_own": [
          "Profile information",
          "Qualifications and ratings",
          "Assignment history",
          "Invoice and payment history",
          "Job matches available to them"
        ],
        "can_access_limited": [
          "Employee first name, job title, general assistance needs",
          "No medical diagnosis; only functional requirements",
          "Workplace accessibility (factual, not health-based)"
        ],
        "cannot_access": [
          "Full GdB percentage or medical details",
          "Budget information",
          "Other assistants' information",
          "Platform finances/commissions"
        ]
      },
      "employer_visibility": {
        "can_access": [
          "Assignment confirmation (assistant assigned, hours, dates)",
          "No health/disability information"
        ],
        "cannot_access": [
          "Medical details",
          "Budget information",
          "Specific assistance needs",
          "Ratings or performance reviews"
        ]
      },
      "platform_staff_access": {
        "customer_support": ["All data for troubleshooting, logged and audited"],
        "data_protection_officer": ["All data for compliance monitoring"],
        "senior_management": ["Anonymized analytics and reports only"],
        "audit_log": ["Access flagged and reviewed; excessive access triggers alert"]
      }
    },
    "data_retention_policy": {
      "active_assignment_data": "Retained for duration of assignment + 3 years for legal/tax purposes",
      "past_assignment_data": "Retained for 7 years (German commercial and tax law requirement)",
      "consent_records": "Retained indefinitely (legal proof requirement)",
      "support_tickets_and_disputes": "Retained for 6 years (statute of limitations)",
      "invoices_and_payments": "Retained for 10 years (German tax law requirement)",
      "communication_logs": "Retained for 1 year after assignment end",
      "user_account_deletion": {
        "process": "30-day notice period; employee/assistant can download data",
        "deletion_mechanism": "Anonymization of PII; aggregated data retained for analytics",
        "permanent_purge": "After 7 years for completed assignments",
        "exception": "Financial records retained per law; identity deleted"
      }
    },
    "security_measures": {
      "data_encryption": {
        "in_transit": "TLS 1.3 for all HTTP connections",
        "at_rest": "AES-256 encryption for health data at rest",
        "database_level": "PostgreSQL native encryption with separate key management"
      },
      "access_control": {
        "authentication": "Multi-factor authentication (email + phone OTP or authenticator app)",
        "authorization": "Role-based access control (RBAC) with least-privilege principle",
        "session_management": "Session timeout after 30 minutes of inactivity",
        "audit_logging": "All data access logged with user ID, timestamp, action, duration"
      },
      "data_breach_protocol": {
        "detection": "Automated monitoring with alerting within 1 hour",
        "notification_timeline": "GDPR 72-hour requirement; notify affected users within 48 hours",
        "dpa_notification": "Notify German data protection authorities simultaneously",
        "documentation": "Incident report filed within 10 days of discovery",
        "remediation": "Security patch deployed within 24-48 hours; user password resets offered"
      },
      "third_party_vendor_requirements": {
        "sub_processors": "Data Processing Agreements (DPA) signed with all vendors",
        "vendor_audit_rights": "Right to audit security controls annually",
        "vendor_data_location": "Data stored in German/EU data centers only",
        "vendor_liability": "Insurance and indemnification clauses mandatory"
      }
    }
  }
}
```

---

## 8. Example Records (Realistic German Data)

### 8.1 Sample Datasets

**Assistant Example – Berlin**
```
Name: Thomas Richter
ID: AS-BER-2024-001523
Location: Berlin-Wedding
Specializations: Mobility assistance, job coaching
Experience: 7 years
Rating: 4.8/5 (38 reviews)
Hourly Rate: €19.50
Hours Available: 25/week
Certifications: Fachkraft für Personenbegleitung (2017), First Aid (2024)
Status: Active, 2 current assignments
```

**Employee Example – Munich**
```
Name: Anna Schwarz
ID: EMP-MUN-2024-004521
Employer: Siemens AG
Disability: Mobility impairment (Post-stroke, GdB 50)
Weekly Assistance Hours: 25
Budget: €2,750/month (SGB IX, Agentur für Arbeit)
YTD Spent: €18,240
Job Title: Senior Project Coordinator
Current Assistant: 1 assigned (3 months tenure)
Status: Active, satisfied
```

**Assignment Example – NRW**
```
Assignment ID: ASSIGN-DUS-2024-002847
Employee: Klaus Weber (EMP-NRW-2024-005123)
Assistant: Maria Hoffmann (AS-DUS-2024-001456)
Duration: Jan 2024–Dec 2024
Weekly Hours: 20
Hourly Rate: €21.00
Total Contract Value: €21,840
Status: Active, mid-contract review
Employee Satisfaction: 4.9/5
Assistant Satisfaction: 4.6/5
Incidents: 0
```

---

## 9. Data Quality & Validation Standards

### 9.1 Quality Assurance Rules

| Data Element | Validation Rule | Error Handling |
|---|---|---|
| Background Check Status | Must be verified within 2 years | Assignment blocked if expired |
| Certification Dates | Expiry must be future-dated | Automatic warning 60 days before expiry |
| Budget Information | Must match SGB IX approval letter | Manual review required; payment held if mismatch |
| Assistance Hours | Total weekly hours ≤ 168 | Auto-reject if exceeds |
| Ratings | Scale 1–5; justified by review text | Flag if rating doesn't match text sentiment |
| Hourly Rates | €12–€35/hour (German regional norm) | Warn if outside range; require justification |
| Coordinates (GPS) | Must be within Germany; accuracy ±10m | Fallback to postal code-level geocoding |

---

## 10. Integration Points with Other Modules

- **Job Carving AI Module:** Employee profiles feed job opportunity recommendations
- **Personal Budget Calculator:** Real-time budget deduction when assignment created
- **AI Rights Consultant:** Health data subject to legal review for privacy compliance
- **Employer Integration Portal:** Employer notified of accommodations; no health data shared

---

## 11. Summary

This data schema provides a comprehensive, GDPR-compliant infrastructure for the Assistant Marketplace while respecting SGB IX requirements. The design prioritizes data minimization, explicit consent, and regulatory compliance in a sensitive health/employment domain.

**Next Steps:** Implement PostgreSQL schema; configure encryption; deploy GDPR audit logging; establish backup/disaster recovery procedures.

---

**Document Version:** 1.0  
**Last Reviewed:** December 2024  
**Classification:** Confidential – Investor Use
