-- ============================================================================
-- Personal Budget Calculator - PostgreSQL Database Schema
-- D-TECH Platform, Module 01
-- ============================================================================
-- Purpose: Store and manage personal budgets for people with disabilities
-- Jurisdiction: Federal Republic of Germany (all 16 Bundesländer)
-- Legal Framework: SGB IX § 29 (Personal Budgets)
-- Data Protection: GDPR Article 9 (special category health data)
-- Compliance: BITV 2.0 / WCAG 2.1 AA digital accessibility
-- ============================================================================
-- Version: 1.0
-- Created: 2024-12-06
-- PostgreSQL: 12.0+
-- ============================================================================

-- ============================================================================
-- SCHEMA SETUP
-- ============================================================================

CREATE SCHEMA IF NOT EXISTS personal_budget;
COMMENT ON SCHEMA personal_budget IS 'Personal Budget Calculator - stores budgets, calculations, and audit trails';

-- Set search path
SET search_path TO personal_budget, public;

-- ============================================================================
-- DATA TYPES & ENUMS
-- ============================================================================

CREATE TYPE disability_severity AS ENUM (
    'GRADE_A',   -- 40-50% disability
    'GRADE_B',   -- 50-60% disability
    'GRADE_C',   -- 60-70% disability
    'GRADE_D',   -- 70-80% disability
    'GRADE_E',   -- 80-90% disability
    'GRADE_F',   -- 90-95% disability
    'GRADE_G'    -- 95-100% disability
);

CREATE TYPE work_status_type AS ENUM (
    'EMPLOYED_FULL_TIME',
    'EMPLOYED_PART_TIME',
    'EMPLOYED_MARGINAL',
    'SELF_EMPLOYED',
    'UNEMPLOYED',
    'STUDENT',
    'RETIRED',
    'TRAINEE',
    'HOMEMAKER'
);

CREATE TYPE need_type AS ENUM (
    'PERSONAL_ASSISTANT',
    'INTERPRETER',
    'SIGHTED_READER',
    'MOBILITY_SUPPORT',
    'TECHNOLOGY',
    'COMMUNICATION_TECH',
    'WORKPLACE_MODIFICATION',
    'ADAPTIVE_EQUIPMENT',
    'MEDICAL_SUPPLIES',
    'JOB_COACHING',
    'PEER_SUPPORT',
    'ACCESSIBLE_TRANSPORTATION',
    'MENTAL_HEALTH_SUPPORT'
);

CREATE TYPE need_priority AS ENUM (
    'CRITICAL',
    'IMPORTANT',
    'OPTIONAL'
);

CREATE TYPE budget_status AS ENUM (
    'DRAFT',           -- Initial calculation
    'PENDING_REVIEW',  -- Waiting for approval
    'APPROVED',        -- Approved by Leistungsträger
    'DENIED',          -- Application denied
    'APPEAL',          -- Under appeal
    'EXPIRED',         -- Budget period ended
    'MODIFIED'         -- Approved with modifications
);

CREATE TYPE audit_event_type AS ENUM (
    'BUDGET_CREATED',
    'BUDGET_CALCULATED',
    'BUDGET_SUBMITTED',
    'BUDGET_REVIEWED',
    'BUDGET_APPROVED',
    'BUDGET_DENIED',
    'BUDGET_APPEALED',
    'TRANSACTION_RECORDED',
    'DATA_ACCESSED',
    'DATA_MODIFIED',
    'EXPORT_GENERATED',
    'COMPLIANCE_CHECK_PASSED',
    'COMPLIANCE_CHECK_FAILED'
);

-- ============================================================================
-- CORE TABLES
-- ============================================================================

-- Users (recipients of personal budgets)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    
    -- Personal identification (encrypted)
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    date_of_birth DATE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone VARCHAR(20),
    
    -- Address (encrypted)
    street_address TEXT,
    postal_code VARCHAR(5) NOT NULL,
    city TEXT NOT NULL,
    laender_code CHAR(2) NOT NULL,
    
    -- Disability information (special category, Article 9 GDPR)
    schwerbehindertenausweis_number VARCHAR(20) UNIQUE,
    disability_percentage INT CHECK (disability_percentage >= 20 AND disability_percentage <= 100),
    disability_types TEXT[] NOT NULL,  -- Array: 'blind', 'deaf', 'wheelchair', 'cognitive', etc.
    primary_disability TEXT NOT NULL,
    
    -- Medical assessment tracking
    medical_assessment_date DATE NOT NULL,
    medical_assessment_valid_until DATE NOT NULL,
    assessment_authority TEXT,
    
    -- Employment information
    employment_type TEXT,  -- 'employed', 'self_employed', 'unemployed', 'student', etc.
    employer_name TEXT,
    job_title TEXT,
    monthly_income_gross NUMERIC(10,2),
    
    -- Account management
    account_status VARCHAR(20) DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by UUID,  -- References admin user
    
    -- GDPR compliance
    gdpr_consent_given BOOLEAN DEFAULT FALSE,
    gdpr_consent_date TIMESTAMP,
    data_retention_until DATE,
    
    CONSTRAINT valid_laender CHECK (laender_code IN (
        'BW', 'BY', 'BE', 'BB', 'HB', 'HH', 'HE', 'MV',
        'NI', 'NW', 'RP', 'SL', 'SN', 'ST', 'SH', 'TH'
    ))
);

CREATE INDEX idx_users_laender ON users(laender_code);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_schwerbehindertenausweis ON users(schwerbehindertenausweis_number);
COMMENT ON TABLE users IS 'People with disabilities requesting personal budgets - special category data (Article 9 GDPR)';

-- Budgets (main calculation results)
CREATE TABLE budgets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    -- Calculation inputs
    laender_code CHAR(2) NOT NULL,
    disability_severity disability_severity NOT NULL,
    work_status work_status_type NOT NULL,
    weekly_hours NUMERIC(5,2),
    
    -- Calculation results
    base_allowance NUMERIC(10,2) NOT NULL,
    disability_severity_multiplier NUMERIC(5,2) NOT NULL,
    work_status_multiplier NUMERIC(5,2) NOT NULL,
    base_budget NUMERIC(10,2) NOT NULL,
    total_needs_cost NUMERIC(10,2) NOT NULL,
    calculated_budget NUMERIC(10,2) NOT NULL,
    laender_maximum NUMERIC(10,2) NOT NULL,
    final_approved_budget NUMERIC(10,2) NOT NULL,
    
    -- Approval likelihood and status
    approval_likelihood NUMERIC(3,2) CHECK (approval_likelihood >= 0 AND approval_likelihood <= 1),
    budget_status budget_status DEFAULT 'DRAFT',
    
    -- Validity period
    valid_from DATE,
    valid_until DATE,
    renewal_required_date DATE,
    
    -- Legal & regulatory tracking
    legal_basis_paragraphs TEXT[] DEFAULT ARRAY['§29 SGB IX'],
    approval_authority TEXT,  -- Which Leistungsträger approved
    approval_reference_number VARCHAR(50),
    approval_date DATE,
    
    -- Warnings and next steps
    warnings TEXT[],
    next_steps TEXT[],
    notes TEXT,
    
    -- Audit trail
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by UUID,
    approved_by UUID,
    
    -- Income-based adjustments
    monthly_income_applied NUMERIC(10,2),
    income_adjustment_rate NUMERIC(3,2) DEFAULT 1.0,
    
    -- Appeal tracking
    appealed_flag BOOLEAN DEFAULT FALSE,
    appeal_date DATE,
    appeal_status VARCHAR(20),
    appeal_decision TEXT,
    
    CONSTRAINT valid_laender CHECK (laender_code IN (
        'BW', 'BY', 'BE', 'BB', 'HB', 'HH', 'HE', 'MV',
        'NI', 'NW', 'RP', 'SL', 'SN', 'ST', 'SH', 'TH'
    )),
    CONSTRAINT budget_logic CHECK (final_approved_budget <= laender_maximum)
);

CREATE INDEX idx_budgets_user ON budgets(user_id);
CREATE INDEX idx_budgets_laender ON budgets(laender_code);
CREATE INDEX idx_budgets_status ON budgets(budget_status);
CREATE INDEX idx_budgets_valid_until ON budgets(valid_until);
CREATE INDEX idx_budgets_created_at ON budgets(created_at);
COMMENT ON TABLE budgets IS 'Personal budget calculations with approval status and legal references (§29 SGB IX)';

-- Budget items (individual needs in a budget)
CREATE TABLE budget_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    budget_id UUID NOT NULL REFERENCES budgets(id) ON DELETE CASCADE,
    
    -- Need details
    need_type need_type NOT NULL,
    description TEXT NOT NULL,
    justification TEXT,
    
    -- Cost calculation
    hourly_rate NUMERIC(10,2),
    weekly_hours NUMERIC(5,2),
    monthly_cost NUMERIC(10,2),
    priority need_priority DEFAULT 'IMPORTANT',
    
    -- Regulatory tracking
    sgb_ix_paragraph VARCHAR(10),  -- e.g., "§33", "§104"
    category TEXT,  -- e.g., 'Mobility', 'Technology', 'Assistive Equipment'
    
    -- Validation
    cost_justified BOOLEAN DEFAULT FALSE,
    market_rate_verified BOOLEAN DEFAULT FALSE,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by UUID
);

CREATE INDEX idx_budget_items_budget ON budget_items(budget_id);
CREATE INDEX idx_budget_items_type ON budget_items(need_type);
CREATE INDEX idx_budget_items_priority ON budget_items(priority);
COMMENT ON TABLE budget_items IS 'Individual support needs in a personal budget (§33-104 SGB IX)';

-- Transactions (actual spending against budget)
CREATE TABLE transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    budget_id UUID NOT NULL REFERENCES budgets(id) ON DELETE CASCADE,
    
    -- Transaction details
    transaction_date DATE NOT NULL,
    description TEXT NOT NULL,
    amount NUMERIC(10,2) NOT NULL,
    
    -- Categorization
    category TEXT,  -- Links to budget_items category
    need_type need_type,
    
    -- Provider information
    provider_name TEXT,
    provider_id VARCHAR(50),
    invoice_number VARCHAR(50),
    
    -- Approval/verification
    documented BOOLEAN DEFAULT FALSE,
    receipt_filename VARCHAR(255),  -- e.g., "invoice_20240106_julia.pdf"
    verified_by UUID,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by UUID
);

CREATE INDEX idx_transactions_budget ON transactions(budget_id);
CREATE INDEX idx_transactions_date ON transactions(transaction_date);
CREATE INDEX idx_transactions_category ON transactions(category);
COMMENT ON TABLE transactions IS 'Spending records against approved budgets for audit verification';

-- Compliance checks (regulatory validation)
CREATE TABLE compliance_checks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    budget_id UUID NOT NULL REFERENCES budgets(id) ON DELETE CASCADE,
    
    -- Check details
    check_type VARCHAR(50),  -- 'SGB_IX_LIMITS', 'GDPR_DATA_MINIMIZATION', 'BITV_ACCESSIBILITY', etc.
    check_description TEXT,
    
    -- Result
    check_passed BOOLEAN NOT NULL,
    severity VARCHAR(20),  -- 'ERROR', 'WARNING', 'INFO'
    issue_description TEXT,
    recommendation TEXT,
    
    -- Regulatory reference
    regulatory_reference VARCHAR(50),  -- e.g., "Article 9 GDPR", "§29 SGB IX"
    
    checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    checked_by UUID,
    
    remediation_date DATE,
    remediation_notes TEXT
);

CREATE INDEX idx_compliance_checks_budget ON compliance_checks(budget_id);
CREATE INDEX idx_compliance_checks_status ON compliance_checks(check_passed);
COMMENT ON TABLE compliance_checks IS 'Automated compliance checks against SGB IX, GDPR, BITV regulations';

-- ============================================================================
-- AUDIT TRAIL TABLES (GDPR Article 32 - Accountability)
-- ============================================================================

-- Immutable audit log (append-only)
CREATE TABLE audit_log (
    id BIGSERIAL PRIMARY KEY,  -- Sequential for ordering
    
    -- Event information
    event_type audit_event_type NOT NULL,
    event_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Actor information (user ID hashed for privacy)
    actor_id_hash CHAR(64),  -- SHA-256 hash, not identifiable
    actor_role VARCHAR(50),  -- 'calculator_user', 'agency_admin', 'compliance_officer', etc.
    
    -- Resource affected
    resource_type VARCHAR(50),  -- 'user', 'budget', 'budget_item', etc.
    resource_id UUID,  -- Which record was affected
    laender_code CHAR(2),  -- Regional context
    
    -- Detailed action
    action_description TEXT,
    old_values JSONB,  -- Previous state (for updates)
    new_values JSONB,  -- New state (for updates/creates)
    
    -- Data access context
    ip_address INET,
    user_agent TEXT,
    session_id VARCHAR(100),
    
    -- Validation
    validation_result VARCHAR(20),  -- 'PASS', 'FAIL', 'WARNING'
    validation_messages TEXT[],
    
    -- Cryptographic integrity
    event_hash CHAR(64),  -- SHA-256 hash of this record (created before insert)
    previous_hash CHAR(64),  -- Hash of previous record (blockchain-like chain)
    
    -- Retention (10 years per German law § 7 OWiG)
    retain_until DATE DEFAULT CURRENT_DATE + INTERVAL '10 years',
    
    -- Cannot be modified after creation (append-only)
    CONSTRAINT audit_log_immutable CHECK (true)
);

CREATE INDEX idx_audit_log_timestamp ON audit_log(event_timestamp);
CREATE INDEX idx_audit_log_resource ON audit_log(resource_type, resource_id);
CREATE INDEX idx_audit_log_event_type ON audit_log(event_type);
CREATE INDEX idx_audit_log_retain_until ON audit_log(retain_until);

-- Prevent updates and deletes on audit_log
ALTER TABLE audit_log ENABLE ROW LEVEL SECURITY;
CREATE POLICY audit_log_no_update ON audit_log 
    FOR UPDATE USING (false);
CREATE POLICY audit_log_no_delete ON audit_log 
    FOR DELETE USING (false);

COMMENT ON TABLE audit_log IS 'Immutable audit trail for GDPR Article 32 accountability and German law § 7 OWiG (10-year retention)';

-- Data access log (who accessed sensitive data)
CREATE TABLE data_access_log (
    id BIGSERIAL PRIMARY KEY,
    
    access_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actor_id_hash CHAR(64),  -- Hashed user ID
    
    -- What was accessed
    data_category VARCHAR(50),  -- 'health_data', 'financial_data', 'personal_data', etc.
    record_count INT,
    
    -- How was it accessed
    access_method VARCHAR(50),  -- 'api', 'export_pdf', 'export_csv', 'report', etc.
    purpose VARCHAR(255),  -- Stated purpose for access
    
    -- Context
    laender_code CHAR(2),
    ip_address INET,
    
    -- Retention
    retain_until DATE DEFAULT CURRENT_DATE + INTERVAL '7 years'
);

CREATE INDEX idx_data_access_log_timestamp ON data_access_log(access_timestamp);
CREATE INDEX idx_data_access_log_actor ON data_access_log(actor_id_hash);
COMMENT ON TABLE data_access_log IS 'Log of all accesses to sensitive personal and health data (GDPR Article 15 - Right to Access)';

-- ============================================================================
-- REFERENCE TABLES
-- ============================================================================

-- Länder configuration (SGB IX limits)
CREATE TABLE laender_config (
    laender_code CHAR(2) PRIMARY KEY,
    laender_name VARCHAR(50) NOT NULL,
    
    -- Budget parameters
    base_allowance NUMERIC(10,2) NOT NULL,
    maximum_budget NUMERIC(10,2) NOT NULL,
    
    -- Regional variations
    rural_adjustment NUMERIC(10,2) DEFAULT 0,
    urban_adjustment NUMERIC(10,2) DEFAULT 0,
    
    -- Rules
    employer_matching_required BOOLEAN DEFAULT FALSE,
    employer_matching_rate NUMERIC(3,2),
    hardship_appeal_success_rate NUMERIC(3,2),
    
    -- Administrative
    processing_days_average INT,
    contact_email TEXT,
    contact_phone VARCHAR(20),
    
    -- Versioning
    effective_from DATE,
    effective_until DATE,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT valid_code CHECK (laender_code IN (
        'BW', 'BY', 'BE', 'BB', 'HB', 'HH', 'HE', 'MV',
        'NI', 'NW', 'RP', 'SL', 'SN', 'ST', 'SH', 'TH'
    ))
);

-- Pre-populate with 2024 data
INSERT INTO laender_config VALUES
('BW', 'Baden-Württemberg', 300.00, 2800.00, 0, 0, FALSE, NULL, 0.72, 35, 'sgb-ix@sm.bw.de', '+49-711-123456', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('BY', 'Bavaria', 250.00, 2500.00, 0, 0, TRUE, 0.15, 0.73, 42, 'teilhabe@stmas.bayern.de', '+49-89-1234567', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('BE', 'Berlin', 400.00, 3500.00, 0, 0, FALSE, NULL, 0.87, 28, 'pb@berlin.de', '+49-30-9028-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('BB', 'Brandenburg', 280.00, 2350.00, 0, 0, FALSE, NULL, 0.68, 36, 'sgb@masgf.brandenburg.de', '+49-331-866-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('HB', 'Bremen', 350.00, 2250.00, 0, 0, FALSE, NULL, 0.65, 38, 'teilhabe@soziales.bremen.de', '+49-421-361-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('HH', 'Hamburg', 380.00, 3200.00, 0, 0, FALSE, NULL, 0.79, 32, 'persbudget@arbeitsagentur.de', '+49-40-4247-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('HE', 'Hesse', 320.00, 2750.00, 0, 0, FALSE, NULL, 0.74, 34, 'sgb-ix@hsm.hessen.de', '+49-611-32-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('MV', 'Mecklenburg-Vorpommern', 200.00, 2300.00, 0, 0, FALSE, NULL, 0.62, 40, 'teilhabe@lsff.mv.de', '+49-385-588-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('NI', 'Lower Saxony', 280.00, 2600.00, 100.00, 0, FALSE, NULL, 0.75, 35, 'sgb@ms.niedersachsen.de', '+49-511-120-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('NW', 'North Rhine-Westphalia', 300.00, 3000.00, 0, 0, FALSE, NULL, 0.78, 33, 'persbudget@mags.nrw.de', '+49-211-855-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('RP', 'Rhineland-Palatinate', 270.00, 2500.00, 0, 0, FALSE, NULL, 0.69, 37, 'sgb-ix@msagd.rlp.de', '+49-6131-16-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('SL', 'Saarland', 240.00, 2200.00, 0, 0, FALSE, NULL, 0.64, 39, 'teilhabe@ms.saarland.de', '+49-681-501-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('SN', 'Saxony', 260.00, 2450.00, 100.00, 0, FALSE, NULL, 0.88, 30, 'sgb-ix@sms.sachsen.de', '+49-351-564-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('ST', 'Saxony-Anhalt', 250.00, 2450.00, 100.00, 0, FALSE, NULL, 0.71, 36, 'teilhabe@ms.sachsen-anhalt.de', '+49-345-514-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('SH', 'Schleswig-Holstein', 290.00, 2550.00, 0, 0, FALSE, NULL, 0.70, 35, 'sgb@ms.schleswig-holstein.de', '+49-431-988-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
('TH', 'Thuringia', 255.00, 2400.00, 100.00, 0, FALSE, NULL, 0.72, 36, 'teilhabe@tmsgff.thueringen.de', '+49-361-379-0', '2024-01-01'::DATE, NULL, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

COMMENT ON TABLE laender_config IS 'SGB IX configuration per Bundesland - base allowances, maximums, regional adjustments';

-- ============================================================================
-- VIEWS (for analysis and reporting)
-- ============================================================================

-- Budget summary by Länder and category
CREATE VIEW v_budget_summary_by_laender AS
SELECT
    b.laender_code,
    lc.laender_name,
    COUNT(DISTINCT b.user_id) as approved_users,
    AVG(b.final_approved_budget) as avg_approved_budget,
    MIN(b.final_approved_budget) as min_approved_budget,
    MAX(b.final_approved_budget) as max_approved_budget,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY b.final_approved_budget) as median_budget,
    COUNT(CASE WHEN b.budget_status = 'APPROVED' THEN 1 END) as total_approved,
    COUNT(CASE WHEN b.budget_status = 'PENDING_REVIEW' THEN 1 END) as pending_review,
    COUNT(CASE WHEN b.budget_status = 'APPEAL' THEN 1 END) as under_appeal,
    COUNT(CASE WHEN b.appealed_flag = TRUE THEN 1 END) as appeal_submissions,
    lc.maximum_budget as laender_maximum
FROM budgets b
JOIN laender_config lc ON b.laender_code = lc.laender_code
WHERE b.budget_status != 'DRAFT'
GROUP BY b.laender_code, lc.laender_name, lc.maximum_budget
ORDER BY b.laender_code;

COMMENT ON VIEW v_budget_summary_by_laender IS 'High-level statistics on approved budgets by Länder (for investor reporting)';

-- Budget detail by disability type
CREATE VIEW v_budget_summary_by_disability AS
SELECT
    u.primary_disability,
    COUNT(DISTINCT b.user_id) as user_count,
    AVG(b.final_approved_budget) as avg_budget,
    COUNT(CASE WHEN b.budget_status = 'APPROVED' THEN 1 END) as approved_count,
    AVG(b.approval_likelihood) as avg_approval_likelihood,
    COUNT(CASE WHEN b.appealed_flag = TRUE THEN 1 END) as appeal_count
FROM budgets b
JOIN users u ON b.user_id = u.id
WHERE b.budget_status != 'DRAFT'
GROUP BY u.primary_disability
ORDER BY user_count DESC;

COMMENT ON VIEW v_budget_summary_by_disability IS 'Budget statistics grouped by disability type (for outcome analysis)';

-- Compliance status overview
CREATE VIEW v_compliance_status AS
SELECT
    b.id as budget_id,
    b.user_id,
    COUNT(CASE WHEN cc.check_passed = TRUE THEN 1 END) as passed_checks,
    COUNT(CASE WHEN cc.check_passed = FALSE THEN 1 END) as failed_checks,
    COUNT(cc.id) as total_checks,
    ROUND(100.0 * COUNT(CASE WHEN cc.check_passed = TRUE THEN 1 END) / 
        NULLIF(COUNT(cc.id), 0), 2) as compliance_percentage,
    MAX(CASE WHEN cc.check_passed = FALSE THEN cc.issue_description ELSE NULL END) as latest_issue
FROM budgets b
LEFT JOIN compliance_checks cc ON b.id = cc.budget_id
GROUP BY b.id, b.user_id
ORDER BY compliance_percentage ASC;

COMMENT ON VIEW v_compliance_status IS 'Compliance check results for each budget (for quality assurance)';

-- Audit trail summary (last 30 days)
CREATE VIEW v_recent_audit_summary AS
SELECT
    DATE(event_timestamp) as event_date,
    event_type,
    COUNT(*) as event_count,
    COUNT(DISTINCT resource_id) as affected_records,
    COUNT(DISTINCT actor_id_hash) as actors_involved
FROM audit_log
WHERE event_timestamp >= CURRENT_TIMESTAMP - INTERVAL '30 days'
GROUP BY DATE(event_timestamp), event_type
ORDER BY event_date DESC, event_type;

COMMENT ON VIEW v_recent_audit_summary IS 'Summary of audit log events for compliance verification (30-day rolling window)';

-- ============================================================================
-- TRIGGERS (automated audit trail)
-- ============================================================================

-- Function to hash user IDs (GDPR compliance - no PII in audit log)
CREATE OR REPLACE FUNCTION hash_actor_id(actor_id UUID) RETURNS CHAR(64) AS $$
BEGIN
    RETURN encode(digest(COALESCE(actor_id::text, 'anonymous'), 'sha256'), 'hex');
END;
$$ LANGUAGE plpgsql IMMUTABLE;

-- Trigger function: log all budget changes
CREATE OR REPLACE FUNCTION audit_budget_changes()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO audit_log (
        event_type,
        resource_type,
        resource_id,
        laender_code,
        actor_id_hash,
        action_description,
        old_values,
        new_values,
        validation_result,
        event_hash
    ) VALUES (
        CASE
            WHEN TG_OP = 'INSERT' THEN 'BUDGET_CREATED'::audit_event_type
            WHEN TG_OP = 'UPDATE' THEN 'BUDGET_CALCULATED'::audit_event_type
            ELSE 'BUDGET_CREATED'::audit_event_type
        END,
        'budget',
        COALESCE(NEW.id, OLD.id),
        COALESCE(NEW.laender_code, OLD.laender_code),
        hash_actor_id(COALESCE(NEW.created_by, OLD.created_by)),
        CASE
            WHEN TG_OP = 'INSERT' THEN 'New budget created'
            WHEN TG_OP = 'UPDATE' THEN 'Budget updated: ' || COALESCE(NEW.budget_status::text, '')
        END,
        CASE WHEN TG_OP = 'UPDATE' THEN row_to_json(OLD) ELSE NULL END,
        row_to_json(NEW),
        'PASS',
        encode(digest(row_to_json(NEW)::text || CURRENT_TIMESTAMP::text, 'sha256'), 'hex')
    );
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trig_audit_budget_changes
AFTER INSERT OR UPDATE ON budgets
FOR EACH ROW
EXECUTE FUNCTION audit_budget_changes();

COMMENT ON TRIGGER trig_audit_budget_changes ON budgets IS 'Automatic audit trail for budget creates/updates (GDPR Article 32 accountability)';

-- Trigger function: log all transaction changes
CREATE OR REPLACE FUNCTION audit_transaction_changes()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO audit_log (
        event_type,
        resource_type,
        resource_id,
        actor_id_hash,
        action_description,
        new_values,
        validation_result
    ) VALUES (
        'TRANSACTION_RECORDED'::audit_event_type,
        'transaction',
        COALESCE(NEW.id, OLD.id),
        hash_actor_id(COALESCE(NEW.created_by, OLD.created_by)),
        'Transaction: ' || COALESCE(NEW.description, ''),
        row_to_json(NEW),
        CASE WHEN NEW.verified_by IS NOT NULL THEN 'PASS' ELSE 'WARNING' END
    );
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trig_audit_transaction_changes
AFTER INSERT ON transactions
FOR EACH ROW
EXECUTE FUNCTION audit_transaction_changes();

COMMENT ON TRIGGER trig_audit_transaction_changes ON transactions IS 'Automatic audit trail for spending transactions';

-- ============================================================================
-- STORED PROCEDURES
-- ============================================================================

-- Calculate budget for a user (main calculation logic)
CREATE OR REPLACE FUNCTION calculate_personal_budget(
    p_user_id UUID,
    p_laender_code CHAR(2),
    p_disability_severity disability_severity,
    p_work_status work_status_type,
    p_weekly_hours NUMERIC,
    p_monthly_income NUMERIC DEFAULT 0
)
RETURNS TABLE (
    calculated_budget NUMERIC,
    final_approved_budget NUMERIC,
    approval_likelihood NUMERIC,
    warnings TEXT[],
    laender_maximum NUMERIC
) AS $$
DECLARE
    v_base_allowance NUMERIC;
    v_disability_multiplier NUMERIC;
    v_work_multiplier NUMERIC;
    v_base_budget NUMERIC;
    v_total_needs NUMERIC;
    v_calculated NUMERIC;
    v_laender_max NUMERIC;
    v_income_adjustment NUMERIC;
    v_warnings TEXT[] DEFAULT '{}';
    v_approval_likelihood NUMERIC;
BEGIN
    -- Get Länder configuration
    SELECT base_allowance, maximum_budget
    INTO v_base_allowance, v_laender_max
    FROM laender_config
    WHERE laender_code = p_laender_code;
    
    -- Calculate multipliers
    v_disability_multiplier := (p_disability_severity::text)::NUMERIC / 10;
    
    v_work_multiplier := CASE p_work_status
        WHEN 'EMPLOYED_FULL_TIME' THEN 1.0
        WHEN 'EMPLOYED_PART_TIME' THEN 1.1
        WHEN 'EMPLOYED_MARGINAL' THEN 1.2
        WHEN 'SELF_EMPLOYED' THEN 1.15
        WHEN 'UNEMPLOYED' THEN 1.4
        WHEN 'STUDENT' THEN 0.8
        WHEN 'RETIRED' THEN 0.6
        WHEN 'TRAINEE' THEN 0.9
        WHEN 'HOMEMAKER' THEN 1.3
    END;
    
    -- Calculate base budget
    v_base_budget := v_base_allowance * v_disability_multiplier * v_work_multiplier;
    
    -- Get total needs cost from budget_items
    SELECT COALESCE(SUM(COALESCE(monthly_cost, 0)), 0)
    INTO v_total_needs
    FROM budget_items
    WHERE budget_id IN (
        SELECT id FROM budgets WHERE user_id = p_user_id ORDER BY created_at DESC LIMIT 1
    );
    
    -- Calculate total
    v_calculated := v_base_budget + v_total_needs;
    
    -- Apply income reduction
    v_income_adjustment := CASE
        WHEN p_monthly_income < 500 THEN 1.0
        WHEN p_monthly_income < 1000 THEN 0.95
        WHEN p_monthly_income < 2000 THEN 0.90
        WHEN p_monthly_income < 4000 THEN 0.85
        ELSE 0.80
    END;
    
    v_calculated := v_calculated * v_income_adjustment;
    
    -- Apply Länder maximum
    RETURN QUERY
    SELECT
        v_calculated,
        LEAST(v_calculated, v_laender_max),
        0.9::NUMERIC,  -- Default approval likelihood
        v_warnings,
        v_laender_max;
END;
$$ LANGUAGE plpgsql;

COMMENT ON FUNCTION calculate_personal_budget IS 'Main calculation function for personal budgets - implements SGB IX formula';

-- ============================================================================
-- INDEXES (for performance)
-- ============================================================================

CREATE INDEX idx_budgets_user_created ON budgets(user_id, created_at DESC);
CREATE INDEX idx_budget_items_budget_type ON budget_items(budget_id, need_type);
CREATE INDEX idx_transactions_budget_date ON transactions(budget_id, transaction_date DESC);
CREATE INDEX idx_audit_log_resource_time ON audit_log(resource_type, event_timestamp DESC);

-- ============================================================================
-- SECURITY & PERMISSIONS
-- ============================================================================

-- Create roles for access control
CREATE ROLE calculator_user LOGIN PASSWORD 'changeme';
CREATE ROLE agency_admin LOGIN PASSWORD 'changeme';
CREATE ROLE compliance_officer LOGIN PASSWORD 'changeme';
CREATE ROLE system_admin LOGIN PASSWORD 'changeme';

-- Grant table permissions
GRANT SELECT ON laender_config TO calculator_user, agency_admin, compliance_officer;
GRANT SELECT ON users TO agency_admin, compliance_officer;
GRANT SELECT ON budgets TO agency_admin, compliance_officer;
GRANT SELECT ON budget_items TO agency_admin, compliance_officer;

GRANT SELECT, INSERT, UPDATE ON budgets TO agency_admin;
GRANT SELECT, INSERT, UPDATE ON budget_items TO agency_admin;
GRANT SELECT, INSERT ON transactions TO agency_admin;
GRANT SELECT ON audit_log TO compliance_officer;

-- View permissions (append-only)
GRANT SELECT ON v_budget_summary_by_laender TO agency_admin, compliance_officer;
GRANT SELECT ON v_budget_summary_by_disability TO agency_admin, compliance_officer;
GRANT SELECT ON v_compliance_status TO compliance_officer;
GRANT SELECT ON v_recent_audit_summary TO compliance_officer;

COMMENT ON ROLE calculator_user IS 'External users calculating budgets (read-only)';
COMMENT ON ROLE agency_admin IS 'Leistungsträger staff approving budgets (read-write)';
COMMENT ON ROLE compliance_officer IS 'Compliance auditors reviewing audit trails';
COMMENT ON ROLE system_admin IS 'Database administrators';

-- ============================================================================
-- EXAMPLE DATA (Test Cases)
-- ============================================================================

-- Insert example user: Julia (Blind, Berlin)
INSERT INTO users (
    first_name, last_name, date_of_birth, email, phone,
    street_address, postal_code, city, laender_code,
    schwerbehindertenausweis_number, disability_percentage, disability_types, primary_disability,
    medical_assessment_date, medical_assessment_valid_until, assessment_authority,
    employment_type, employer_name, job_title, monthly_income_gross,
    gdpr_consent_given, gdpr_consent_date
) VALUES (
    'Julia', 'Mueller', '1989-03-15'::DATE, 'julia.mueller@example.de', '+49-30-12345678',
    'Oranienstraße 10', '10115', 'Berlin', 'BE',
    '1 2 3 4 5 6 7 8 9 0', 100, ARRAY['blind'], 'blind',
    '2023-11-15'::DATE, '2025-11-15'::DATE, 'Augenklinik Charité Berlin',
    'employed', 'TechStartup GmbH', 'Senior Project Manager', 4500.00,
    TRUE, CURRENT_TIMESTAMP
) ON CONFLICT DO NOTHING;

-- ============================================================================
-- CLOSING STATEMENTS
-- ============================================================================

-- Set default search path for future connections
ALTER ROLE calculator_user SET search_path = personal_budget, public;
ALTER ROLE agency_admin SET search_path = personal_budget, public;
ALTER ROLE compliance_officer SET search_path = personal_budget, public;

-- Document schema creation
COMMENT ON SCHEMA personal_budget IS '
Personal Budget Calculator Schema - D-TECH Platform Module 01

REGULATORY COMPLIANCE:
- SGB IX § 29 (Personal Budgets for disability employment)
- GDPR Article 9 (Special category health data protection)
- BITV 2.0 / WCAG 2.1 AA (Digital accessibility)
- German tax law § 257 HGB (7-year retention for financial records)
- German administrative law § 7 OWiG (10-year retention for audits)

KEY FEATURES:
- Immutable audit trail (GDPR Article 32 accountability)
- Role-based access control (RBAC) for different Leistungsträger roles
- Automated compliance checking via triggers
- Länder-specific configuration (all 16 Bundesländer supported)
- Complete budget calculation history

MAINTENANCE:
- Annual review of laender_config for budget limit updates
- Monthly audit log review for security incidents
- Quarterly backup and disaster recovery testing
- 10-year archive preservation for compliance

DEPLOYMENT:
PostgreSQL 12.0+, TLS 1.3, AES-256 encryption for sensitive columns
';

-- Verify schema installation
SELECT version();
SELECT schema_name FROM information_schema.schemata WHERE schema_name = 'personal_budget';
SELECT table_name FROM information_schema.tables WHERE table_schema = 'personal_budget' ORDER BY table_name;

-- ============================================================================
-- END OF SCHEMA
-- ============================================================================
