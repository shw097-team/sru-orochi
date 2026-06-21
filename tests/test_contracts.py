"""
Test: Contract validation engine works correctly.
"""

import pytest
from sru_orochi.contracts import ContractValidator, ValidationStatus


def test_validator_creation():
    """Test that validator can be instantiated."""
    validator = ContractValidator()
    assert validator is not None
    assert validator.strict_source_authority is True


def test_validator_no_blocked_claims_pass():
    """Test validation passes when no blocked claims present."""
    validator = ContractValidator()
    result = validator.validate_no_blocked_claims([
        "CUSTOM_CLAIM_A",
        "CUSTOM_CLAIM_B",
    ])
    assert result.status == ValidationStatus.PASS


def test_validator_no_blocked_claims_fail():
    """Test validation fails when blocked claims present."""
    validator = ContractValidator()
    result = validator.validate_no_blocked_claims([
        "CUSTOM_CLAIM",
        "RUNTIME_PASS",
        "CI_PASS",
    ])
    assert result.status == ValidationStatus.FAIL
    assert "RUNTIME_PASS" in result.message
    assert "CI_PASS" in result.message


def test_validator_allowed_verdict_pass():
    """Test that allowed verdicts pass validation."""
    validator = ContractValidator()
    for verdict in ["PASS_M3_CANDIDATE", "PARTIAL_M3", "FAIL_M3", "TEMP_CLOSED_M3"]:
        result = validator.validate_verdict_is_allowed(verdict)
        assert result.status == ValidationStatus.PASS


def test_validator_allowed_verdict_fail():
    """Test that disallowed verdicts fail validation."""
    validator = ContractValidator()
    for verdict in ["FINAL_PASS", "RUNTIME_PASS", "DEPLOYED", "SELF_PASS"]:
        result = validator.validate_verdict_is_allowed(verdict)
        assert result.status == ValidationStatus.FAIL


def test_validator_results_summary():
    """Test that validation results can be summarized."""
    validator = ContractValidator()
    validator.validate_no_blocked_claims(["SAFE_CLAIM"])
    validator.validate_verdict_is_allowed("PASS_M3_CANDIDATE")
    
    summary = validator.get_results_summary()
    assert summary["total_checks"] == 2
    assert summary["passed"] == 2
    assert summary["failed"] == 0
