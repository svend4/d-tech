# Leistungsträger API Specification

## Overview

This specification defines the RESTful API for integrating D-TECH with Leistungsträger (benefit providers) in Germany, enabling automated referral of job placements and funding allocation.

## Base URL

```
https://api.d-tech.de/v1/leistungstraker
```

## Authentication

All requests require Bearer token authentication:

```
Authorization: Bearer {access_token}
X-API-Key: {provider_key}
```

## Endpoints

### 1. Service Discovery

#### GET /services
Retrieve available Leistungsträger services and funding programs

**Response:**
```json
{
  "services": [
    {
      "id": "arbeitsagentur-001",
      "name": "Arbeitsagentur Berlin",
      "type": "employment_agency",
      "region": "Berlin",
      "funding_programs": [
        "job_placement",
        "training",
        "assistive_technology"
      ],
      "max_annual_funding": 50000
    }
  ]
}
```

### 2. Referral Management

#### POST /referrals
Submit employment referral to Leistungsträger

**Request:**
```json
{
  "candidate_id": "cand-12345",
  "candidate_name": "Max Mustermann",
  "disability_type": "hearing_impairment",
  "job_id": "job-56789",
  "employer_id": "emp-98765",
  "job_title": "Software Developer",
  "salary": 45000,
  "start_date": "2024-01-15",
  "accommodation_type": "sign_language_interpreter",
  "estimated_cost": 5000,
  "leistungstraker_id": "arbeitsagentur-001",
  "metadata": {
    "source": "d-tech_platform",
    "user_consent": true
  }
}
```

**Response:**
```json
{
  "referral_id": "ref-11111",
  "status": "submitted",
  "timestamp": "2024-01-10T10:00:00Z",
  "tracking_url": "https://leistungstraker.de/track/ref-11111"
}
```

#### GET /referrals/{referralId}
Check referral processing status

**Response:**
```json
{
  "referral_id": "ref-11111",
  "status": "approved",
  "approval_date": "2024-01-12T14:30:00Z",
  "funding_amount": 5000,
  "funding_start_date": "2024-01-15",
  "case_manager": "Anna Mueller",
  "case_manager_email": "a.mueller@arbeitsagentur.de",
  "case_manager_phone": "+49-30-5555-0001",
  "next_review_date": "2024-04-15",
  "notes": "Approved with priority support"
}
```

#### PUT /referrals/{referralId}
Update referral details (employment status changes)

**Request:**
```json
{
  "status": "completed",
  "job_started": "2024-01-15",
  "employee_feedback": "Very satisfied with job and accommodations",
  "employer_feedback": "Excellent employee, highly productive"
}
```

#### DELETE /referrals/{referralId}
Withdraw referral (before approval only)

### 3. Funding Management

#### GET /funding-options
List available funding programs by region and disability type

**Query Parameters:**
- `region`: State/Bundesland (e.g., "Berlin", "Bavaria")
- `disability_type`: Category of disability
- `job_sector`: Industry/sector

**Response:**
```json
{
  "funding_programs": [
    {
      "id": "fund-001",
      "name": "Zuschuss zum Lohn (Wage Subsidy)",
      "max_amount": 70000,
      "max_duration_months": 24,
      "eligibility": {
        "disability_severity": "moderate_to_severe",
        "employment_status": "long_term_unemployed",
        "min_working_hours": 15
      },
      "leistungstraker": "arbeitsagentur-001"
    },
    {
      "id": "fund-002",
      "name": "Zuschuss zu Hilfsmitteln (Assistive Tech Subsidy)",
      "max_amount": 50000,
      "one_time": true,
      "eligibility": {
        "disability_severity": "any",
        "equipment_types": ["computer", "mobility", "communication"]
      },
      "leistungstraker": "arbeitsagentur-001"
    }
  ],
  "total_available": 120000
}
```

#### POST /funding-requests
Submit funding request

**Request:**
```json
{
  "referral_id": "ref-11111",
  "funding_program_id": "fund-001",
  "requested_amount": 36000,
  "justification": "Wage subsidy for first 24 months of employment",
  "supporting_documents": ["assessment_report", "job_contract", "accommodation_plan"]
}
```

**Response:**
```json
{
  "funding_request_id": "freq-22222",
  "status": "pending_review",
  "submitted_date": "2024-01-10T10:00:00Z",
  "estimated_decision_date": "2024-01-24"
}
```

### 4. Compliance & Reporting

#### GET /compliance/status
Check employer compliance with SGB IX

**Response:**
```json
{
  "employer_id": "emp-98765",
  "employer_name": "Tech Innovations GmbH",
  "disability_employment_rate": 3.2,
  "required_rate": 5.0,
  "compliance_status": "non_compliant",
  "deficiency_amount": 15000,
  "recommendations": [
    "Increase hiring of people with disabilities",
    "Provide workplace accommodations",
    "Partner with disability employment agencies"
  ]
}
```

#### POST /compliance/report
Submit quarterly compliance report

**Request:**
```json
{
  "reporting_period": "Q4 2023",
  "disabled_employees": 5,
  "total_employees": 150,
  "accommodations_provided": 8,
  "total_accommodation_cost": 25000,
  "placements_via_dtech": 3
}
```

### 5. Analytics & Insights

#### GET /analytics/placements
Retrieve placement statistics

**Query Parameters:**
- `start_date`: YYYY-MM-DD
- `end_date`: YYYY-MM-DD
- `region`: Optional

**Response:**
```json
{
  "period": "2024-01-01 to 2024-12-31",
  "total_placements": 342,
  "successful_placements": 298,
  "success_rate": 87.1,
  "average_salary": 42500,
  "retention_rate_6m": 92.3,
  "retention_rate_12m": 88.7,
  "by_disability_type": {
    "mobility_impairment": 95,
    "hearing_impairment": 67,
    "visual_impairment": 54,
    "cognitive_disability": 48,
    "mental_health_condition": 38
  },
  "by_funding_program": {
    "wage_subsidy": 185,
    "assistive_tech": 78,
    "training": 65,
    "supported_employment": 14
  }
}
```

#### GET /analytics/roi
Return on Investment analysis for Leistungsträger

**Response:**
```json
{
  "analysis_period": "2024",
  "total_funding": 1500000,
  "tax_revenue_generated": 850000,
  "social_welfare_savings": 1200000,
  "employment_created": 342,
  "average_cost_per_placement": 4386,
  "roi_percentage": 137.5,
  "payback_period_months": 8.2
}
```

## Error Handling

### Error Response Format
```json
{
  "error_code": "ERR_001",
  "message": "Invalid referral data",
  "details": {
    "field": "disability_type",
    "issue": "Unknown disability category"
  },
  "timestamp": "2024-01-10T10:00:00Z"
}
```

### Error Codes
- `ERR_001`: Invalid request parameters
- `ERR_002`: Missing required fields
- `ERR_003`: Unauthorized access
- `ERR_004`: Resource not found
- `ERR_005`: Leistungsträger not available
- `ERR_006`: Funding program not applicable
- `ERR_500`: Server error

## Rate Limiting

- 1,000 requests per hour per API key
- 100 concurrent requests
- Burst limit: 50 requests per 10 seconds

## Pagination

All list endpoints support pagination:

```
GET /referrals?page=2&limit=50
```

**Response includes:**
```json
{
  "data": [...],
  "pagination": {
    "page": 2,
    "limit": 50,
    "total": 342,
    "pages": 7
  }
}
```

## Webhooks

Subscribe to real-time events:

```json
{
  "event_type": "referral.approved",
  "url": "https://d-tech.de/webhooks/leistungstraker",
  "events": [
    "referral.submitted",
    "referral.approved",
    "referral.rejected",
    "funding.awarded",
    "funding.denied",
    "placement.completed"
  ]
}
```

## Implementation Guidelines

### Request Signing
All requests must be signed with HMAC-SHA256:

```
X-Signature: sha256={HMAC-SHA256(request_body, api_secret)}
```

### Data Security
- All data encrypted in transit (TLS 1.3)
- PII encrypted at rest (AES-256)
- GDPR compliance with data retention policies
- Full audit trail of all API calls

### Version Management
- Current version: v1
- Deprecation timeline: 24 months notice
- Backward compatibility maintained for 2 versions

## Support

- **Documentation:** https://docs.d-tech.de/leistungstraker
- **Support Email:** api-support@d-tech.de
- **Issue Tracking:** https://github.com/svend4/d-tech/issues
- **SLA:** 99.9% uptime, <5min response time for critical issues

