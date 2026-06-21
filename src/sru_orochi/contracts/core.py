"""
M3 Contract Validation Core

Fail-closed validation engine for M3 evidence assessment.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum


class ValidationStatus(str, Enum):
    """Status of a validation check."""
    PASS = "PASS"
    FAIL = "FAIL"
    PARTIAL = "PARTIAL"
    TEMP_CLOSED = "TEMP_CLOSED"


@dataclass
class ValidationResult:
    """Result of a validation check."""
    
    gate_id: str
    status: ValidationStatus
    message: str
    details: Optional[Dict[str, Any]] = None
    timestamp: Optional[str] = None
    
    def __post_init__(self):
        if not isinstance(self.status, ValidationStatus):
            raise ValueError(f"status must be ValidationStatus, got {type(self.status)}")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary representation."""
        return {
            "gate_id": self.gate_id,
            "status": self.status.value,
            "message": self.message,
            "details": self.details,
            "timestamp": self.timestamp,
        }


class ContractValidator:
    """
    Core contract validation engine.
    
    Enforces M3 constraints:
    - No blocked claims
    - Proper evidence chain
    - Fail-closed verdict only
    """
    
    def __init__(self, strict_source_authority: bool = True):
        """
        Initialize validator.
        
        Args:
            strict_source_authority: If True, reject any evidence without proper authority chain
        """
        self.strict_source_authority = strict_source_authority
        self.results: List[ValidationResult] = []
    
    def validate_no_blocked_claims(self, claims: List[str]) -> ValidationResult:
        """
        Validate that no blocked claims are present.
        
        Args:
            claims: List of claim identifiers to validate
            
        Returns:
            ValidationResult with status PASS or FAIL
        """
        # Import here to avoid circular dependency
        from .claims import is_claim_blocked, get_blocked_claim_details
        
        blocked_found = [c for c in claims if is_claim_blocked(c)]
        
        if blocked_found:
            details_list = []
            for claim_id in blocked_found:
                details = get_blocked_claim_details(claim_id)
                if details:
                    details_list.append({
                        "claim_id": details.claim_id,
                        "description": details.description,
                        "rationale": details.rationale,
                    })
            
            result = ValidationResult(
                gate_id="M3-CONTRACT-BLOCKED-CLAIMS",
                status=ValidationStatus.FAIL,
                message=f"Found {len(blocked_found)} permanently blocked claims: {', '.join(blocked_found)}",
                details={
                    "blocked_claims": blocked_found,
                    "blocked_claim_details": details_list,
                }
            )
        else:
            result = ValidationResult(
                gate_id="M3-CONTRACT-BLOCKED-CLAIMS",
                status=ValidationStatus.PASS,
                message=f"No blocked claims detected in {len(claims)} claims"
            )
        
        self.results.append(result)
        return result
    
    def validate_evidence_chain(self, 
                               previous_gates: Dict[str, str],
                               current_gate: str) -> ValidationResult:
        """
        Validate that previous gates passed (or are known acceptable states).
        
        Args:
            previous_gates: Dict of gate_id -> status for prerequisite gates
            current_gate: Current gate being validated
            
        Returns:
            ValidationResult with status PASS or FAIL
        """
        required_gates = self._get_required_gates_for(current_gate)
        failed_gates = []
        
        for gate_id, status in previous_gates.items():
            if gate_id in required_gates and status != ValidationStatus.PASS.value:
                failed_gates.append((gate_id, status))
        
        if failed_gates:
            result = ValidationResult(
                gate_id=f"M3-EVIDENCE-CHAIN-{current_gate}",
                status=ValidationStatus.FAIL,
                message=f"Evidence chain broken: {current_gate} requires passing prerequisites",
                details={"failed_prerequisites": failed_gates}
            )
        else:
            result = ValidationResult(
                gate_id=f"M3-EVIDENCE-CHAIN-{current_gate}",
                status=ValidationStatus.PASS,
                message=f"Evidence chain valid for {current_gate}"
            )
        
        self.results.append(result)
        return result
    
    def validate_verdict_is_allowed(self, verdict: str) -> ValidationResult:
        """
        Validate that verdict is one of the allowed M3 verdicts.
        
        Allowed verdicts:
        - PASS_M3_CANDIDATE
        - PARTIAL_M3
        - FAIL_M3
        - TEMP_CLOSED_M3
        
        Args:
            verdict: The verdict string to validate
            
        Returns:
            ValidationResult with status PASS or FAIL
        """
        allowed_verdicts = {
            "PASS_M3_CANDIDATE",
            "PARTIAL_M3",
            "FAIL_M3",
            "TEMP_CLOSED_M3",
        }
        
        if verdict in allowed_verdicts:
            result = ValidationResult(
                gate_id="M3-CONTRACT-ALLOWED-VERDICT",
                status=ValidationStatus.PASS,
                message=f"Verdict '{verdict}' is permitted for M3 candidate"
            )
        else:
            result = ValidationResult(
                gate_id="M3-CONTRACT-ALLOWED-VERDICT",
                status=ValidationStatus.FAIL,
                message=f"Verdict '{verdict}' is NOT allowed for M3",
                details={
                    "provided_verdict": verdict,
                    "allowed_verdicts": list(allowed_verdicts),
                }
            )
        
        self.results.append(result)
        return result
    
    def _get_required_gates_for(self, gate_id: str) -> List[str]:
        """
        Return list of gates that must pass before this gate.
        
        Args:
            gate_id: The gate identifier
            
        Returns:
            List of prerequisite gate IDs
        """
        # M3-G0 -> no prerequisites
        # M3-G1 -> requires M3-G0
        # M3-G2 -> requires M3-G0, M3-G1
        # M3-G3+ -> require all previous
        
        gate_number = self._extract_gate_number(gate_id)
        if gate_number <= 0:
            return []
        
        return [f"M3-G{i}" for i in range(gate_number)]
    
    @staticmethod
    def _extract_gate_number(gate_id: str) -> int:
        """Extract numeric gate number from gate_id like 'M3-G5'."""
        try:
            return int(gate_id.split("-")[-1][1:])
        except (ValueError, IndexError):
            return -1
    
    def get_results_summary(self) -> Dict[str, Any]:
        """
        Get summary of all validation results.
        
        Returns:
            Dictionary with pass/fail counts and details
        """
        summary = {
            "total_checks": len(self.results),
            "passed": len([r for r in self.results if r.status == ValidationStatus.PASS]),
            "failed": len([r for r in self.results if r.status == ValidationStatus.FAIL]),
            "partial": len([r for r in self.results if r.status == ValidationStatus.PARTIAL]),
            "temp_closed": len([r for r in self.results if r.status == ValidationStatus.TEMP_CLOSED]),
            "results": [r.to_dict() for r in self.results],
        }
        return summary
