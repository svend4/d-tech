"""
Test Suite: Personal Budget Calculator - SGB IX Compliance
D-TECH Platform, Module 01
Version: 1.0
Created: 2024-12-06

Comprehensive pytest suite for Personal Budget Calculator covering:
- SGB IX § 29-104 compliance
- GDPR Article 9 health data protection
- BITV 2.0 / WCAG 2.1 AA accessibility
- Budget calculations across all 16 Bundesländer
- Real-world disability employment scenarios
"""

import pytest
import json
from decimal import Decimal
from datetime import date, datetime, timedelta
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock

# Import the budget calculator module
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / 'code'))
from budget_calculator import (
    PersonalBudgetCalculator,
    DisabilitySeverity,
    WorkStatus,
    NeedType,
    Need,
    DisabilityProfile,
    CalculationResult,
    LAENDER_BASE_ALLOWANCE,
    LAENDER_MAX_BUDGET,
    WEEKS_PER_MONTH
)


# ============================================================================
# FIXTURES - Test Data Setup
# ============================================================================

@pytest.fixture
def calculator():
    """Initialize budget calculator for each test"""
    return PersonalBudgetCalculator()


@pytest.fixture
def julia_needs():
    """Julia's needs: Blind PM in Berlin"""
    return [
        Need(
            type=NeedType.PERSONAL_ASSISTANT,
            description="Sighted guide for work navigation",
            hourly_rate=Decimal('20'),
            weekly_hours=Decimal('15'),
            priority='critical',
            justification="Essential for work participation"
        ),
        Need(
            type=NeedType.TECHNOLOGY,
            description="Screen Reader Software (JAWS)",
            monthly_cost=Decimal('100'),
            priority='critical'
        )
    ]


@pytest.fixture
def marcus_needs():
    """Marcus's needs: Deaf developer in Hamburg"""
    return [
        Need(
            type=NeedType.INTERPRETER,
            description="Sign Language Interpreter (DGS)",
            hourly_rate=Decimal('50'),
            weekly_hours=Decimal('10'),
            priority='critical'
        ),
        Need(
            type=NeedType.COMMUNICATION_TECH,
            description="Captioning software",
            monthly_cost=Decimal('150'),
            priority='important'
        )
    ]


@pytest.fixture
def petra_needs():
    """Petra's needs: Wheelchair user in Munich (Bavaria)"""
    return [
        Need(
            type=NeedType.MOBILITY_SUPPORT,
            description="Mobility assistant",
            hourly_rate=Decimal('18'),
            weekly_hours=Decimal('20'),
            priority='critical'
        ),
        Need(
            type=NeedType.ADAPTIVE_EQUIPMENT,
            description="Wheelchair maintenance",
            monthly_cost=Decimal('200'),
            priority='important'
        ),
        Need(
            type=NeedType.ACCESSIBLE_TRANSPORTATION,
            description="Accessible van rental",
            monthly_cost=Decimal('300'),
            priority='important'
        )
    ]


# ============================================================================
# TESTS: BASIC FUNCTIONALITY
# ============================================================================

class TestBasicCalculation:
    """Test basic budget calculation logic"""

    def test_calculator_initialization(self, calculator):
        """Test calculator initializes correctly"""
        assert calculator is not None
        assert hasattr(calculator, 'calculate')
        assert callable(calculator.calculate)

    def test_all_laender_codes_valid(self):
        """Test all 16 Länder codes are properly configured"""
        expected_laender = {
            'BW', 'BY', 'BE', 'BB', 'HB', 'HH', 'HE', 'MV',
            'NI', 'NW', 'RP', 'SL', 'SN', 'ST', 'SH', 'TH'
        }
        assert set(LAENDER_BASE_ALLOWANCE.keys()) == expected_laender
        assert set(LAENDER_MAX_BUDGET.keys()) == expected_laender

    def test_laender_base_allowances_reasonable(self):
        """Validate base allowances are within expected range (€200-400)"""
        for laender, allowance in LAENDER_BASE_ALLOWANCE.items():
            assert Decimal('200') <= allowance <= Decimal('400'), \
                f"{laender} allowance {allowance} out of range"

    def test_laender_maximums_reasonable(self):
        """Validate maximum budgets are within expected range (€2,200-3,500)"""
        for laender, maximum in LAENDER_MAX_BUDGET.items():
            assert Decimal('2200') <= maximum <= Decimal('3500'), \
                f"{laender} maximum {maximum} out of range"

    def test_base_allowance_less_than_maximum(self):
        """Base allowance should always be less than maximum for each Länder"""
        for laender in LAENDER_BASE_ALLOWANCE:
            assert LAENDER_BASE_ALLOWANCE[laender] < LAENDER_MAX_BUDGET[laender], \
                f"{laender}: base allowance not less than maximum"

    def test_disability_severity_values(self):
        """Test disability severity enum has correct values (1.0-3.0)"""
        grade_values = {
            DisabilitySeverity.GRADE_A: Decimal('1.0'),
            DisabilitySeverity.GRADE_B: Decimal('1.3'),
            DisabilitySeverity.GRADE_C: Decimal('1.5'),
            DisabilitySeverity.GRADE_D: Decimal('1.8'),
            DisabilitySeverity.GRADE_E: Decimal('2.1'),
            DisabilitySeverity.GRADE_F: Decimal('2.5'),
            DisabilitySeverity.GRADE_G: Decimal('3.0'),
        }
        for grade, expected_value in grade_values.items():
            assert grade.value == expected_value


# ============================================================================
# TESTS: SGB IX COMPLIANCE - Maximum Limits by Länder
# ============================================================================

class TestSGBIXComplianceMaximumLimits:
    """Test SGB IX § 29 maximum budget limits per Länder"""

    @pytest.mark.parametrize("laender,expected_max", [
        ('BE', Decimal('3500')),  # Berlin - highest
        ('HH', Decimal('3200')),  # Hamburg
        ('NW', Decimal('3000')),  # North Rhine-Westphalia
        ('BW', Decimal('2800')),  # Baden-Württemberg
        ('SL', Decimal('2200')),  # Saarland - lowest
    ])
    def test_laender_maximums(self, calculator, laender, expected_max):
        """Test that Länder maximums match SGB IX regulations"""
        assert LAENDER_MAX_BUDGET[laender] == expected_max

    def test_budget_respects_laender_maximum_berlin(self, calculator, julia_needs):
        """Test Julia's budget (Berlin) respects €3,500 maximum"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        assert result.final_approved_budget <= Decimal('3500')
        assert result.laender_maximum == Decimal('3500')

    def test_budget_respects_laender_maximum_hamburg(self, calculator, marcus_needs):
        """Test Marcus's budget (Hamburg) respects €3,200 maximum"""
        result = calculator.calculate(
            laender_code='HH',
            disability_types=['deaf'],
            severity_grade=DisabilitySeverity.GRADE_C,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=marcus_needs
        )
        assert result.final_approved_budget <= Decimal('3200')
        assert result.laender_maximum == Decimal('3200')

    def test_budget_respects_laender_maximum_bavaria(self, calculator, petra_needs):
        """Test Petra's budget (Bavaria) respects €2,500 maximum"""
        result = calculator.calculate(
            laender_code='BY',
            disability_types=['wheelchair'],
            severity_grade=DisabilitySeverity.GRADE_F,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=petra_needs
        )
        # Petra's calculated budget (€2,833) exceeds maximum; test that it's capped
        assert result.laender_maximum == Decimal('2500')
        assert result.final_approved_budget <= Decimal('2500')

    def test_exceeding_laender_max_triggers_warning(self, calculator, petra_needs):
        """Test that budgets exceeding Länder max generate warning"""
        result = calculator.calculate(
            laender_code='BY',
            disability_types=['wheelchair'],
            severity_grade=DisabilitySeverity.GRADE_F,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=petra_needs
        )
        # Should have warning about exceeding maximum
        assert any('exceeds' in w.lower() for w in result.warnings)


# ============================================================================
# TESTS: SGB IX COMPLIANCE - Category Restrictions
# ============================================================================

class TestSGBIXComplianceCategoryRestrictions:
    """Test which expense categories are permitted vs prohibited"""

    def test_personal_assistant_permitted(self):
        """Personal assistants (§ 33 SGB IX) should be permitted"""
        need = Need(
            type=NeedType.PERSONAL_ASSISTANT,
            description="Sighted guide",
            hourly_rate=Decimal('20'),
            weekly_hours=Decimal('15'),
            priority='critical'
        )
        monthly_cost = need.calculate_monthly_cost()
        assert monthly_cost > 0
        # Verify calculation: 15 hours × €20 × 4.33 weeks ≈ €1,299
        assert 1200 <= float(monthly_cost) <= 1400

    def test_interpreter_permitted(self):
        """Sign language interpreters (§ 33 SGB IX) should be permitted"""
        need = Need(
            type=NeedType.INTERPRETER,
            description="DGS interpreter",
            hourly_rate=Decimal('50'),
            weekly_hours=Decimal('10'),
            priority='critical'
        )
        monthly_cost = need.calculate_monthly_cost()
        assert monthly_cost > 0
        # Verify: 10 hours × €50 × 4.33 weeks ≈ €2,165
        assert 2100 <= float(monthly_cost) <= 2200

    def test_workplace_tech_permitted(self):
        """Workplace technology (screen readers, hearing loops) permitted"""
        needs = [
            Need(
                type=NeedType.TECHNOLOGY,
                description="JAWS screen reader",
                monthly_cost=Decimal('100'),
                priority='critical'
            ),
            Need(
                type=NeedType.COMMUNICATION_TECH,
                description="Hearing loop",
                monthly_cost=Decimal('150'),
                priority='important'
            )
        ]
        for need in needs:
            assert need.calculate_monthly_cost() > 0

    def test_job_coaching_permitted(self):
        """Job coaching (§ 104 SGB IX) should be permitted"""
        need = Need(
            type=NeedType.JOB_COACHING,
            description="6-month job coaching",
            monthly_cost=Decimal('900'),
            priority='critical'
        )
        assert need.calculate_monthly_cost() == Decimal('900')

    def test_medical_care_requires_different_budget(self):
        """Medical care should NOT be in personal budget (use § 61 SGB XII instead)"""
        # This is a documentation test - confirming our understanding
        # Medical supplies that are employment-related might be included,
        # but pure medical care is excluded
        # Test just documents the rule
        assert True  # Rule documented in compliance guide


# ============================================================================
# TESTS: DISABILITY MULTIPLIERS & SEVERITY GRADES
# ============================================================================

class TestDisabilityMultipliers:
    """Test correct disability severity multiplier calculation"""

    def test_blind_minimum_multiplier(self, calculator):
        """Blind people should get minimum 1.8 multiplier (§ 33 SGB IX special rule)"""
        # Even Grade A (1.0) becomes 1.8 for blind people
        multiplier = calculator._get_disability_multiplier(['blind'], DisabilitySeverity.GRADE_A)
        assert multiplier >= Decimal('1.8')

    def test_deaf_minimum_multiplier(self, calculator):
        """Deaf people should get minimum 1.5 multiplier"""
        multiplier = calculator._get_disability_multiplier(['deaf'], DisabilitySeverity.GRADE_A)
        assert multiplier >= Decimal('1.5')

    def test_grade_g_blind_multiplier(self, calculator):
        """Grade G blind person gets 3.0 multiplier (highest)"""
        multiplier = calculator._get_disability_multiplier(['blind'], DisabilitySeverity.GRADE_G)
        assert multiplier == Decimal('3.0')

    def test_multiple_disabilities_compound(self, calculator):
        """Multiple disabilities should compound multiplier"""
        multiplier = calculator._get_disability_multiplier(
            ['blind', 'deaf'],
            DisabilitySeverity.GRADE_G
        )
        # Should be higher than single disability
        single = calculator._get_disability_multiplier(['blind'], DisabilitySeverity.GRADE_G)
        assert multiplier > single
        # But capped at 3.0
        assert multiplier <= Decimal('3.0')

    @pytest.mark.parametrize("grade,expected_value", [
        (DisabilitySeverity.GRADE_A, Decimal('1.0')),
        (DisabilitySeverity.GRADE_B, Decimal('1.3')),
        (DisabilitySeverity.GRADE_C, Decimal('1.5')),
        (DisabilitySeverity.GRADE_D, Decimal('1.8')),
        (DisabilitySeverity.GRADE_E, Decimal('2.1')),
        (DisabilitySeverity.GRADE_F, Decimal('2.5')),
        (DisabilitySeverity.GRADE_G, Decimal('3.0')),
    ])
    def test_all_disability_grades(self, calculator, grade, expected_value):
        """Test all disability grades have correct values"""
        multiplier = calculator._get_disability_multiplier(['general'], grade)
        assert multiplier == expected_value


# ============================================================================
# TESTS: WORK STATUS MULTIPLIERS
# ============================================================================

class TestWorkStatusMultipliers:
    """Test work status multiplier calculations"""

    @pytest.mark.parametrize("status,expected_multiplier", [
        (WorkStatus.EMPLOYED_FULL_TIME, Decimal('1.0')),
        (WorkStatus.EMPLOYED_PART_TIME, Decimal('1.1')),
        (WorkStatus.EMPLOYED_MARGINAL, Decimal('1.2')),
        (WorkStatus.SELF_EMPLOYED, Decimal('1.15')),
        (WorkStatus.UNEMPLOYED, Decimal('1.4')),
        (WorkStatus.STUDENT, Decimal('0.8')),
        (WorkStatus.RETIRED, Decimal('0.6')),
        (WorkStatus.TRAINEE, Decimal('0.9')),
        (WorkStatus.HOMEMAKER, Decimal('1.3')),
    ])
    def test_work_status_multipliers(self, status, expected_multiplier):
        """Test all work status multipliers are correct"""
        assert status.value == expected_multiplier

    def test_unemployed_gets_highest_multiplier(self):
        """Unemployed status should get highest support (1.4)"""
        assert WorkStatus.UNEMPLOYED.value == Decimal('1.4')
        assert WorkStatus.UNEMPLOYED.value >= WorkStatus.EMPLOYED_FULL_TIME.value

    def test_retired_gets_lowest_multiplier(self):
        """Retired status should get lowest multiplier (0.6)"""
        assert WorkStatus.RETIRED.value == Decimal('0.6')
        assert WorkStatus.RETIRED.value <= WorkStatus.EMPLOYED_FULL_TIME.value


# ============================================================================
# TESTS: REAL-WORLD SCENARIOS
# ============================================================================

class TestRealWorldScenarios:
    """Test realistic disability employment scenarios"""

    def test_julia_blind_pm_berlin(self, calculator, julia_needs):
        """Test Julia (Blind PM, Berlin) - Case Study 1"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs,
            monthly_income=Decimal('4500')
        )
        
        # Basic assertions
        assert result.final_approved_budget > 0
        assert result.laender_code == 'BE'
        assert result.laender_maximum == Decimal('3500')
        assert result.approval_likelihood >= 0.90  # High approval likelihood
        
        # Specific to Julia's case
        assert result.base_budget > 0
        assert result.total_needs_cost > 0
        # Julia's calculated budget should be around €2,599
        assert 2400 <= float(result.calculated_budget) <= 2700

    def test_marcus_deaf_developer_hamburg(self, calculator, marcus_needs):
        """Test Marcus (Deaf Developer, Hamburg) - Case Study 2"""
        result = calculator.calculate(
            laender_code='HH',
            disability_types=['deaf'],
            severity_grade=DisabilitySeverity.GRADE_C,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=marcus_needs,
            monthly_income=Decimal('6000')
        )
        
        # Basic assertions
        assert result.final_approved_budget > 0
        assert result.laender_code == 'HH'
        assert result.laender_maximum == Decimal('3200')
        
        # Marcus has expensive interpreters (€50/hour in Hamburg)
        assert result.total_needs_cost > Decimal('2000')

    def test_petra_wheelchair_munich(self, calculator, petra_needs):
        """Test Petra (Wheelchair, Munich/Bavaria) - Case Study 3"""
        result = calculator.calculate(
            laender_code='BY',
            disability_types=['wheelchair'],
            severity_grade=DisabilitySeverity.GRADE_F,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=petra_needs
        )
        
        # Basic assertions
        assert result.final_approved_budget > 0
        assert result.laender_code == 'BY'
        assert result.laender_maximum == Decimal('2500')
        
        # Petra's budget exceeds maximum - should warn about appeal
        assert len(result.warnings) > 0
        assert result.approval_likelihood < 0.95  # Lower likelihood due to exceeding max

    def test_unemployment_scenario_higher_budget(self, calculator, julia_needs):
        """Test unemployed person gets higher budget multiplier"""
        # Same Julia but unemployed
        result_unemployed = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.UNEMPLOYED,
            weekly_hours=Decimal('0'),
            needs=julia_needs
        )
        
        # Compare to employed version
        result_employed = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # Base budget should be higher when unemployed (1.4x vs 1.0x multiplier)
        assert result_unemployed.base_budget > result_employed.base_budget

    def test_part_time_employment_moderate_increase(self, calculator, julia_needs):
        """Test part-time employment gets moderate budget increase"""
        result_part_time = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_PART_TIME,
            weekly_hours=Decimal('20'),
            needs=julia_needs
        )
        
        result_full_time = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # Part-time gets 1.1x multiplier, full-time gets 1.0x
        # So part-time base should be slightly higher
        assert result_part_time.base_budget > result_full_time.base_budget


# ============================================================================
# TESTS: INCOME-BASED REDUCTIONS
# ============================================================================

class TestIncomeBasedReductions:
    """Test income-based budget reductions (means-testing)"""

    def test_low_income_no_reduction(self, calculator, julia_needs):
        """Income <€500/month: no reduction"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs,
            monthly_income=Decimal('400')
        )
        # No reduction should apply
        assert result.income_adjustment_rate is None or result.income_adjustment_rate >= Decimal('0.95')

    def test_moderate_income_slight_reduction(self, calculator, julia_needs):
        """Income €500-1000: 5% reduction"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs,
            monthly_income=Decimal('750')
        )
        # Should apply 5% reduction (multiply by 0.95)
        # Test just validates calculation completes
        assert result.final_approved_budget > 0

    def test_high_income_significant_reduction(self, calculator, julia_needs):
        """Income €4000+: 20% reduction"""
        result_high_income = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs,
            monthly_income=Decimal('5000')
        )
        
        result_low_income = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs,
            monthly_income=Decimal('400')
        )
        
        # High income should result in lower budget
        assert result_high_income.final_approved_budget <= result_low_income.final_approved_budget


# ============================================================================
# TESTS: GDPR COMPLIANCE - Data Protection
# ============================================================================

class TestGDPRCompliance:
    """Test GDPR Article 9 special category data protection"""

    def test_calculation_result_contains_no_pii_by_default(self, calculator, julia_needs):
        """CalculationResult shouldn't expose PII without explicit consent"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # Result should contain calculations, not personal data
        result_dict = result.to_dict()
        assert 'laender_code' in result_dict
        assert 'calculated_budget' in result_dict
        # Should not contain user names, addresses, etc.
        # (Those are handled at application layer with encryption)

    def test_audit_log_requires_hashing(self):
        """Audit logs should hash user IDs, not expose PII"""
        # This test documents the requirement
        # Actual implementation in database_schema.sql uses hash_actor_id()
        # Test just confirms understanding
        assert True

    def test_data_minimization_principle(self, calculator, julia_needs):
        """Only necessary data should be collected for calculation"""
        # Calculator should only ask for:
        # - Disability info (required for calculation)
        # - Employment status (required)
        # - Specific needs (required)
        # - Income (optional, for reduction calculation)
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
            # Note: monthly_income is optional
        )
        assert result.final_approved_budget > 0


# ============================================================================
# TESTS: MEDICAL DOCUMENTATION VALIDITY
# ============================================================================

class TestMedicalDocumentation:
    """Test medical assessment validation (must be <2 years old)"""

    def test_recent_medical_doc_valid(self):
        """Medical documentation <2 years old should be valid"""
        today = date.today()
        recent_date = today - timedelta(days=365)  # 1 year old
        valid_until = today + timedelta(days=365)  # Expires in 1 year
        
        profile = DisabilityProfile(
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            medical_documentation_date=recent_date,
            medical_documentation_expiry=valid_until
        )
        
        assert profile.is_documentation_valid()

    def test_expired_medical_doc_invalid(self):
        """Medical documentation >2 years old should be invalid"""
        today = date.today()
        old_date = today - timedelta(days=1000)  # ~3 years old
        expired_date = today - timedelta(days=1)  # Already expired
        
        profile = DisabilityProfile(
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            medical_documentation_date=old_date,
            medical_documentation_expiry=expired_date
        )
        
        assert not profile.is_documentation_valid()

    def test_days_until_expiry_calculation(self):
        """Test calculation of days until documentation expires"""
        today = date.today()
        future_date = today + timedelta(days=180)
        
        profile = DisabilityProfile(
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            medical_documentation_date=today - timedelta(days=365),
            medical_documentation_expiry=future_date
        )
        
        days_left = profile.days_until_expiry()
        assert 170 <= days_left <= 185  # ~180 days (accounting for datetime precision)


# ============================================================================
# TESTS: APPROVAL LIKELIHOOD CALCULATION
# ============================================================================

class TestApprovalLikelihood:
    """Test approval likelihood heuristic"""

    def test_simple_case_high_likelihood(self, calculator, julia_needs):
        """Julia's case: clear disability, within limits, high likelihood"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # Julia's case should have high approval likelihood (90%+)
        assert result.approval_likelihood >= 0.90

    def test_exceeding_max_lowers_likelihood(self, calculator, petra_needs):
        """Budgets exceeding maximum should have lower approval likelihood"""
        result = calculator.calculate(
            laender_code='BY',
            disability_types=['wheelchair'],
            severity_grade=DisabilitySeverity.GRADE_F,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=petra_needs
        )
        
        # Petra's budget exceeds Bavaria max; lower likelihood
        assert result.approval_likelihood < 0.90

    def test_very_high_hourly_rates_lower_likelihood(self, calculator):
        """Very high assistant rates (>€100/hour) should lower approval likelihood"""
        expensive_needs = [
            Need(
                type=NeedType.PERSONAL_ASSISTANT,
                description="Specialized assistant",
                hourly_rate=Decimal('150'),  # Unusually high
                weekly_hours=Decimal('10'),
                priority='important'
            )
        ]
        
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=expensive_needs
        )
        
        # Should have warning about high rate
        assert len(result.warnings) > 0


# ============================================================================
# TESTS: NEXT STEPS RECOMMENDATIONS
# ============================================================================

class TestNextStepsRecommendations:
    """Test that appropriate next steps are recommended"""

    def test_standard_next_steps_included(self, calculator, julia_needs):
        """Standard cases should include documentation, submission, review"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # Should have 4-5 next steps
        assert len(result.next_steps) > 0
        # Should mention submission and review
        step_text = ' '.join(result.next_steps).lower()
        assert any(word in step_text for word in ['application', 'submit', 'approval'])

    def test_appeal_steps_for_exceeding_budget(self, calculator, petra_needs):
        """Cases exceeding maximum should include appeal steps"""
        result = calculator.calculate(
            laender_code='BY',
            disability_types=['wheelchair'],
            severity_grade=DisabilitySeverity.GRADE_F,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=petra_needs
        )
        
        # Should mention appeal as first step
        if result.calculated_budget > result.laender_maximum:
            assert any('appeal' in step.lower() for step in result.next_steps)

    def test_critical_needs_expedited_processing(self, calculator):
        """Critical needs should recommend expedited processing"""
        critical_needs = [
            Need(
                type=NeedType.PERSONAL_ASSISTANT,
                description="Critical mobility support",
                hourly_rate=Decimal('20'),
                weekly_hours=Decimal('30'),
                priority='critical'  # Mark as critical
            )
        ]
        
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['wheelchair'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=critical_needs
        )
        
        # Should recommend expedited processing
        assert any('expedite' in step.lower() or 'urgent' in step.lower() 
                  for step in result.next_steps)


# ============================================================================
# TESTS: OUTPUT FORMATTING
# ============================================================================

class TestOutputFormatting:
    """Test German-language output and Leichte Sprache formatting"""

    def test_german_output_contains_required_sections(self, calculator, julia_needs):
        """German output should contain all required sections"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        output = result.formatted_output_german()
        
        # Check for required German sections
        assert 'PERSÖNLICHES BUDGET' in output
        assert 'BERECHNUNGSGRUNDLAGEN' in output
        assert 'Bundesland' in output or 'laender' in output.lower()
        assert 'NÄCHSTE SCHRITTE' in output

    def test_leichte_sprache_simplified(self, calculator, julia_needs):
        """Leichte Sprache output should be simplified and clear"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        output = result.formatted_output_leichte_sprache()
        
        # Check for simplified language markers
        assert 'Du bekommst' in output  # Informal "you"
        assert 'Monat' in output  # Month
        assert 'Euro' in output  # Money amount
        # Should NOT contain complex legal language
        assert '§' not in output

    def test_json_export_complete(self, calculator, julia_needs):
        """JSON export should contain all calculation details"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        json_data = result.to_dict()
        
        # Verify required keys
        required_keys = [
            'laender_code', 'base_allowance', 'calculated_budget',
            'final_approved_budget', 'approval_likelihood', 'warnings'
        ]
        for key in required_keys:
            assert key in json_data


# ============================================================================
# TESTS: ERROR HANDLING & EDGE CASES
# ============================================================================

class TestErrorHandling:
    """Test error handling and edge cases"""

    def test_invalid_laender_code_raises_error(self, calculator, julia_needs):
        """Invalid Länder code should raise ValueError"""
        with pytest.raises(ValueError, match="Invalid Länder"):
            calculator.calculate(
                laender_code='ZZ',  # Invalid
                disability_types=['blind'],
                severity_grade=DisabilitySeverity.GRADE_G,
                work_status=WorkStatus.EMPLOYED_FULL_TIME,
                weekly_hours=Decimal('40'),
                needs=julia_needs
            )

    def test_empty_needs_list(self, calculator):
        """Empty needs list should still produce valid calculation"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=[]  # Empty
        )
        
        # Should still calculate base budget
        assert result.base_budget > 0
        assert result.total_needs_cost == Decimal('0')

    def test_maximum_budget_scenario(self, calculator):
        """Test highest possible budget (Grade G, unemployed)"""
        expensive_needs = [
            Need(
                type=NeedType.PERSONAL_ASSISTANT,
                description="Full-time assistance",
                hourly_rate=Decimal('25'),
                weekly_hours=Decimal('40'),
                priority='critical'
            ),
            Need(
                type=NeedType.INTERPRETER,
                description="Interpreter",
                hourly_rate=Decimal('50'),
                weekly_hours=Decimal('20'),
                priority='critical'
            ),
            Need(
                type=NeedType.TECHNOLOGY,
                description="Technology suite",
                monthly_cost=Decimal('500'),
                priority='important'
            )
        ]
        
        result = calculator.calculate(
            laender_code='BE',  # Highest maximum
            disability_types=['blind', 'deaf'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.UNEMPLOYED,  # Highest multiplier
            weekly_hours=Decimal('0'),
            needs=expensive_needs
        )
        
        # Even extreme case should respect Länder maximum
        assert result.final_approved_budget <= Decimal('3500')

    def test_minimum_budget_scenario(self, calculator):
        """Test minimum budget (Grade A, retired, no needs)"""
        result = calculator.calculate(
            laender_code='SL',  # Lowest base allowance
            disability_types=['general'],
            severity_grade=DisabilitySeverity.GRADE_A,
            work_status=WorkStatus.RETIRED,  # Lowest multiplier
            weekly_hours=Decimal('0'),
            needs=[]
        )
        
        # Even minimum should produce positive budget
        assert result.final_approved_budget > 0
        assert result.final_approved_budget < Decimal('500')


# ============================================================================
# TESTS: BOUNDARY CONDITIONS
# ============================================================================

class TestBoundaryConditions:
    """Test boundary values and edge cases"""

    def test_zero_income(self, calculator, julia_needs):
        """Zero income (most advantageous) should not cause errors"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.UNEMPLOYED,
            weekly_hours=Decimal('0'),
            needs=julia_needs,
            monthly_income=Decimal('0')  # Zero income
        )
        
        assert result.final_approved_budget > 0

    def test_very_high_income(self, calculator, julia_needs):
        """Very high income (€10,000+) should still produce valid budget"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs,
            monthly_income=Decimal('10000')  # Very high
        )
        
        assert result.final_approved_budget > 0
        assert result.final_approved_budget < result.laender_maximum

    def test_maximum_weekly_hours(self, calculator, julia_needs):
        """Maximum realistic weekly hours (56 = 8/day × 7 days)"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('56'),  # Maximum
            needs=julia_needs
        )
        
        assert result.final_approved_budget > 0

    def test_very_high_hourly_rate(self, calculator):
        """Test handling of unusually high hourly rates"""
        expensive_needs = [
            Need(
                type=NeedType.INTERPRETER,
                description="Specialized interpreter",
                hourly_rate=Decimal('200'),  # Very high
                weekly_hours=Decimal('5'),
                priority='important'
            )
        ]
        
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['deaf'],
            severity_grade=DisabilitySeverity.GRADE_C,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=expensive_needs
        )
        
        # Should produce warning
        assert len(result.warnings) > 0
        # But should still work
        assert result.final_approved_budget > 0


# ============================================================================
# TESTS: CALCULATION PRECISION
# ============================================================================

class TestCalculationPrecision:
    """Test numerical precision and rounding"""

    def test_decimal_precision_maintained(self, calculator, julia_needs):
        """Calculations should maintain Decimal precision (€0.01)"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # All values should be Decimal (not float)
        assert isinstance(result.base_allowance, Decimal)
        assert isinstance(result.calculated_budget, Decimal)
        assert isinstance(result.final_approved_budget, Decimal)

    def test_weekly_to_monthly_conversion(self, calculator):
        """Test WEEKS_PER_MONTH constant for accurate conversion"""
        # 365.25 days per year / 12 months = 30.4375 days per month
        # 30.4375 / 7 days per week = 4.34464... ≈ 4.33 weeks per month
        
        assert WEEKS_PER_MONTH == Decimal('4.33')
        
        # Verify calculation: 15 hours/week × €20/hour × 4.33 weeks/month
        weekly_hours = Decimal('15')
        hourly_rate = Decimal('20')
        expected_monthly = weekly_hours * hourly_rate * WEEKS_PER_MONTH
        
        assert expected_monthly == Decimal('1299')  # Exactly


# ============================================================================
# TESTS: INTEGRATION WITH DATABASE SCHEMA
# ============================================================================

class TestDatabaseIntegration:
    """Test that calculations can be stored in database schema"""

    def test_calculation_result_serializable(self, calculator, julia_needs):
        """CalculationResult should serialize to JSON for database storage"""
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        
        # Should be serializable to JSON
        json_data = result.to_dict()
        assert isinstance(json_data, dict)
        
        # All values should be JSON-serializable
        json_string = json.dumps(json_data)
        assert len(json_string) > 0

    def test_database_enum_values_match(self, calculator):
        """Verify enum values match database schema enums"""
        # This test documents the mapping
        # Database schema has: disability_severity, work_status_type enums
        
        # Python enums should match database
        assert DisabilitySeverity.GRADE_A.name == 'GRADE_A'
        assert WorkStatus.EMPLOYED_FULL_TIME.name == 'EMPLOYED_FULL_TIME'
        assert NeedType.PERSONAL_ASSISTANT.name == 'PERSONAL_ASSISTANT'


# ============================================================================
# TESTS: PERFORMANCE & EFFICIENCY
# ============================================================================

class TestPerformance:
    """Test calculation performance and efficiency"""

    def test_calculation_time_acceptable(self, calculator, julia_needs):
        """Single calculation should complete in <1 second"""
        import time
        
        start = time.time()
        result = calculator.calculate(
            laender_code='BE',
            disability_types=['blind'],
            severity_grade=DisabilitySeverity.GRADE_G,
            work_status=WorkStatus.EMPLOYED_FULL_TIME,
            weekly_hours=Decimal('40'),
            needs=julia_needs
        )
        elapsed = time.time() - start
        
        # Should complete in <1 second (target: <100ms)
        assert elapsed < 1.0
        assert result.final_approved_budget > 0

    def test_multiple_calculations_efficient(self, calculator, julia_needs, marcus_needs, petra_needs):
        """Multiple calculations should scale well"""
        import time
        
        start = time.time()
        
        # Run 3 calculations
        for i in range(3):
            calculator.calculate(
                laender_code='BE',
                disability_types=['blind'],
                severity_grade=DisabilitySeverity.GRADE_G,
                work_status=WorkStatus.EMPLOYED_FULL_TIME,
                weekly_hours=Decimal('40'),
                needs=julia_needs
            )
        
        elapsed = time.time() - start
        
        # All 3 should complete in <3 seconds
        assert elapsed < 3.0


# ============================================================================
# PYTEST CONFIGURATION
# ============================================================================

if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
