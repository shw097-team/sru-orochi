"""
M3 Validation Functions

High-level validation functions for M3 evidence assessment.
"""

from typing import List, Dict, Tuple
from .claims import is_claim_blocked, BLOCKED_CLAIMS_REGISTRY
from .core import ValidationResult, ValidationStatus, ContractValidator


def verify_claims_blocked(claims_to_test: List[str]) -> Tuple[bool, List[str]]:
    """
    Verify that all provided claims remain blocked.
    
    Args:
        claims_to_test: List of claim identifiers
        
    Returns:
        Tuple of (all_blocked, blocked_claims)
    """
    blocked = [c for c in claims_to_test if is_claim_blocked(c)]
    all_blocked = len(blocked) == len(claims_to_test)
    return all_blocked, blocked


def verify_no_blocked_claims_in_evidence(evidence_dict: Dict) -> ValidationResult:
    """
    Scan evidence dictionary for any blocked claim references.
    
    Args:
        evidence_dict: Dictionary containing evidence data
        
    Returns:
        ValidationResult
    """
    validator = ContractValidator()
    
    # Extract all string values and check for claim matches
    found_blocked_claims = []
    
    def scan_value(value):
        if isinstance(value, str):
            for claim in BLOCKED_CLAIMS_REGISTRY:
                if claim.lower() in value.lower():
                    found_blocked_claims.append(claim)
        elif isinstance(value, dict):
            for v in value.values():
                scan_value(v)
        elif isinstance(value, list):
            for item in value:
                scan_value(item)
    
    scan_value(evidence_dict)
    
    if found_blocked_claims:
        result = ValidationResult(
            gate_id="M3-EVIDENCE-SCAN-BLOCKED-CLAIMS",
            status=ValidationStatus.FAIL,
            message=f"Found {len(set(found_blocked_claims))} blocked claim references in evidence",
            details={"found_claims": list(set(found_blocked_claims))}
        )
    else:
        result = ValidationResult(
            gate_id="M3-EVIDENCE-SCAN-BLOCKED-CLAIMS",
            status=ValidationStatus.PASS,
            message="No blocked claims detected in evidence"
        )
    
    return result


def validate_skeleton_structure(root_path: str) -> ValidationResult:
    """
    Validate that required skeleton files exist.
    
    Args:
        root_path: Root directory path to validate
        
    Returns:
        ValidationResult
    """
    import os
    
    required_files = [
        "pyproject.toml",
        "LICENSE",
        "Makefile",
        "src/sru_orochi/__init__.py",
        "src/sru_orochi/contracts/__init__.py",
        "src/sru_orochi/contracts/claims.py",
        "src/sru_orochi/contracts/core.py",
        "src/sru_orochi/contracts/validators.py",
        "tests/test_import.py",
        "tests/test_contracts.py",
        "tests/test_blocked_claims.py",
        "scripts/verify_m3_skeleton.py",
        "scripts/scan_m3_secrets.py",
        "scripts/collect_m3_evidence.py",
    ]
    
    missing = []
    for file_path in required_files:
        full_path = os.path.join(root_path, file_path)
        if not os.path.exists(full_path):
            missing.append(file_path)
    
    if missing:
        result = ValidationResult(
            gate_id="M3-SKELETON-STRUCTURE",
            status=ValidationStatus.FAIL,
            message=f"Missing {len(missing)} required skeleton files",
            details={"missing_files": missing}
        )
    else:
        result = ValidationResult(
            gate_id="M3-SKELETON-STRUCTURE",
            status=ValidationStatus.PASS,
            message=f"All {len(required_files)} required skeleton files present"
        )
    
    return result
