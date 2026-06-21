"""
Test: Package import works correctly.
"""

import pytest


def test_sru_orochi_import():
    """Test that sru_orochi package can be imported."""
    import sru_orochi
    assert sru_orochi.__version__ == "0.0.0+m3"


def test_contracts_import():
    """Test that contracts module can be imported."""
    from sru_orochi import contracts
    assert contracts is not None


def test_claims_registry_import():
    """Test that BlockedClaim and registry can be imported."""
    from sru_orochi.contracts import BlockedClaim, BLOCKED_CLAIMS_REGISTRY
    assert isinstance(BLOCKED_CLAIMS_REGISTRY, set)
    assert len(BLOCKED_CLAIMS_REGISTRY) > 0


def test_validator_import():
    """Test that ContractValidator can be imported."""
    from sru_orochi.contracts import ContractValidator
    validator = ContractValidator()
    assert validator is not None


def test_package_exports():
    """Test that all expected exports are available."""
    from sru_orochi import (
        BlockedClaim,
        BLOCKED_CLAIMS_REGISTRY,
        ContractValidator,
        ValidationResult,
        verify_claims_blocked,
    )
    assert all([
        BlockedClaim,
        BLOCKED_CLAIMS_REGISTRY,
        ContractValidator,
        ValidationResult,
        verify_claims_blocked,
    ])
