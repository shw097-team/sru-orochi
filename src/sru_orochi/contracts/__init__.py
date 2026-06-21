"""
SRU_OROCHI Contracts Module

Fail-closed contract enforcement for M3 evidence validation.
"""

from .claims import BlockedClaim, BLOCKED_CLAIMS_REGISTRY
from .core import ContractValidator, ValidationResult, ValidationStatus
from .validators import verify_claims_blocked

__all__ = [
    "BlockedClaim",
    "BLOCKED_CLAIMS_REGISTRY",
    "ContractValidator",
    "ValidationResult",
    "ValidationStatus",
    "verify_claims_blocked",
]
