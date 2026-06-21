"""
SRU_OROCHI M3 - Minimal Core Skeleton

A fail-closed contract enforcement system for M3 evidence candidate validation.
Enforces strict claim validation and blocks production-unsafe verdicts.
"""

__version__ = "0.0.0+m3"
__author__ = "SRU_OROCHI Contributors"

from .contracts.claims import BlockedClaim, BLOCKED_CLAIMS_REGISTRY
from .contracts.core import ContractValidator, ValidationResult, ValidationStatus
from .contracts.validators import verify_claims_blocked

__all__ = [
    "BlockedClaim",
    "BLOCKED_CLAIMS_REGISTRY",
    "ContractValidator",
    "ValidationResult",
    "ValidationStatus",
    "verify_claims_blocked",
]
