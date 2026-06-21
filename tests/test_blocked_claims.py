"""
Test: Blocked claims remain permanently blocked.
"""

import pytest
from sru_orochi.contracts.claims import (
    is_claim_blocked,
    get_blocked_claim_details,
    BLOCKED_CLAIMS_REGISTRY,
    BlockedClaim,
)


def test_blocked_claims_registry_not_empty():
    """Test that blocked claims registry exists and is not empty."""
    assert isinstance(BLOCKED_CLAIMS_REGISTRY, set)
    assert len(BLOCKED_CLAIMS_REGISTRY) > 0


def test_runtime_pass_is_blocked():
    """Test that RUNTIME_PASS is permanently blocked."""
    assert is_claim_blocked("RUNTIME_PASS") is True


def test_ci_pass_is_blocked():
    """Test that CI_PASS is permanently blocked."""
    assert is_claim_blocked("CI_PASS") is True


def test_deployed_is_blocked():
    """Test that DEPLOYED is permanently blocked."""
    assert is_claim_blocked("DEPLOYED") is True


def test_production_pass_is_blocked():
    """Test that PRODUCTION_PASS is permanently blocked."""
    assert is_claim_blocked("PRODUCTION_PASS") is True


def test_self_pass_is_blocked():
    """Test that SELF_PASS is permanently blocked."""
    assert is_claim_blocked("SELF_PASS") is True


def test_direct_main_write_is_blocked():
    """Test that DIRECT_MAIN_WRITE is permanently blocked."""
    assert is_claim_blocked("DIRECT_MAIN_WRITE") is True


def test_omoc_repo_claims_blocked():
    """Test that old OMOC repo claims are blocked."""
    assert is_claim_blocked("OMOC_REPO_AS_FORMAL_SRU_REPO") is True
    assert is_claim_blocked("OLD_OMOC_REPO_IS_FORMAL_SRU_REPO") is True


def test_workflow_activated_is_blocked():
    """Test that active workflow without SHA pin is blocked."""
    assert is_claim_blocked("WORKFLOW_ACTIVATED") is True


def test_final_pass_is_blocked():
    """Test that FINAL_PASS is permanently blocked."""
    assert is_claim_blocked("FINAL_PASS") is True


def test_unconditional_pass_is_blocked():
    """Test that UNCONDITIONAL_PASS is permanently blocked."""
    assert is_claim_blocked("UNCONDITIONAL_PASS") is True


def test_non_blocked_claim():
    """Test that non-blocked claims return False."""
    assert is_claim_blocked("CUSTOM_SAFE_CLAIM") is False
    assert is_claim_blocked("USER_DEFINED_CLAIM") is False


def test_blocked_claim_details():
    """Test that blocked claim details can be retrieved."""
    details = get_blocked_claim_details("RUNTIME_PASS")
    assert details is not None
    assert isinstance(details, BlockedClaim)
    assert details.claim_id == "RUNTIME_PASS"
    assert details.always_blocked is True
    assert details.enforcement == "HARD_BLOCK"


def test_all_blocked_claims_have_details():
    """Test that all blocked claims have documentation."""
    for claim_id in BLOCKED_CLAIMS_REGISTRY:
        details = get_blocked_claim_details(claim_id)
        assert details is not None, f"Claim {claim_id} missing details"
        assert details.always_blocked is True
        assert details.enforcement == "HARD_BLOCK"
