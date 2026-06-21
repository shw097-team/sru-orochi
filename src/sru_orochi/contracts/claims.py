"""
M3 Blocked Claims Registry

Fail-closed contract enforcement. These claims are PERMANENTLY BLOCKED
regardless of human approval, timestamps, or automated attestation.
"""

from dataclasses import dataclass, field
from typing import Set, Optional


@dataclass
class BlockedClaim:
    """Represents a claim that must remain blocked for M3 safety."""
    
    claim_id: str
    description: str
    rationale: str
    enforcement: str = "HARD_BLOCK"  # Cannot be overridden
    always_blocked: bool = True  # Even with human_approval=True
    
    def __post_init__(self):
        if not self.always_blocked:
            raise ValueError(f"BlockedClaim {self.claim_id} must have always_blocked=True")


# Registry of permanently blocked claims
BLOCKED_CLAIMS_REGISTRY: Set[str] = {
    "RUNTIME_PASS",              # No runtime/production readiness claim
    "CI_PASS",                   # No CI workflow execution claim
    "DEPLOYED",                  # No deployment claim
    "PRODUCTION_PASS",           # No production safety claim
    "TOOLCHAIN_ADOPTED",         # No adoption of toolchain/standards as permanent
    "NO_TT",                      # No technical tracking avoidance
    "SELF_PASS",                 # No self-validation verdict
    "DIRECT_MAIN_WRITE",         # No direct writes to main branch
    "OMOC_REPO_AS_FORMAL_SRU_REPO",    # Old OMOC cannot be formal SRU
    "OLD_OMOC_REPO_IS_FORMAL_SRU_REPO", # Reject using old OMOC as formal
    "BRANCH_PROTECTION_ENABLED",  # No branch protection claim
    "ARTIFACT_ATTESTATION_ENABLED",  # No attestation activation claim
    "UNCONDITIONAL_PASS",         # No unconditional passing verdict
    "FINAL_PASS",                 # M3 is candidate-only
    "WORKFLOW_ACTIVATED",         # No active workflow without SHA pin
}

# Detailed claim definitions
BLOCKED_CLAIMS_DETAILS = {
    "RUNTIME_PASS": BlockedClaim(
        claim_id="RUNTIME_PASS",
        description="Runtime environment acceptance claim",
        rationale="M3 does not guarantee runtime safety. Only candidate status.",
        enforcement="HARD_BLOCK",
    ),
    "CI_PASS": BlockedClaim(
        claim_id="CI_PASS",
        description="CI pipeline execution success claim",
        rationale="M3 produces candidate evidence only. CI gates are gating checks, not pass verdicts.",
        enforcement="HARD_BLOCK",
    ),
    "DEPLOYED": BlockedClaim(
        claim_id="DEPLOYED",
        description="Deployment or rollout claim",
        rationale="M3 is pre-deployment. No deployment claim is permitted.",
        enforcement="HARD_BLOCK",
    ),
    "PRODUCTION_PASS": BlockedClaim(
        claim_id="PRODUCTION_PASS",
        description="Production readiness or acceptance claim",
        rationale="M3 candidate. Production acceptance requires separate process.",
        enforcement="HARD_BLOCK",
    ),
    "TOOLCHAIN_ADOPTED": BlockedClaim(
        claim_id="TOOLCHAIN_ADOPTED",
        description="Permanent toolchain adoption claim",
        rationale="Toolchain adoption requires explicit M4+ process with stakeholder review.",
        enforcement="HARD_BLOCK",
    ),
    "NO_TT": BlockedClaim(
        claim_id="NO_TT",
        description="No technical tracking required claim",
        rationale="M3 requires full technical tracking (TT ledger) in evidence pack.",
        enforcement="HARD_BLOCK",
    ),
    "SELF_PASS": BlockedClaim(
        claim_id="SELF_PASS",
        description="Self-validation or auto-acceptance claim",
        rationale="M3 verdicts require human review boundary. No self-pass permitted.",
        enforcement="HARD_BLOCK",
    ),
    "DIRECT_MAIN_WRITE": BlockedClaim(
        claim_id="DIRECT_MAIN_WRITE",
        description="Direct write to main branch",
        rationale="M3 operations on feature branch only. Main branch is provenance-only.",
        enforcement="HARD_BLOCK",
    ),
    "OMOC_REPO_AS_FORMAL_SRU_REPO": BlockedClaim(
        claim_id="OMOC_REPO_AS_FORMAL_SRU_REPO",
        description="Using old OMOC repo as formal SRU_OROCHI repo",
        rationale="Old OMOC and formal SRU are separate. M3 uses formal public repo only.",
        enforcement="HARD_BLOCK",
    ),
    "OLD_OMOC_REPO_IS_FORMAL_SRU_REPO": BlockedClaim(
        claim_id="OLD_OMOC_REPO_IS_FORMAL_SRU_REPO",
        description="Treating old OMOC repo as the formal SRU_OROCHI repo",
        rationale="M3 formal repo is separate. Old OMOC content is reference only.",
        enforcement="HARD_BLOCK",
    ),
    "BRANCH_PROTECTION_ENABLED": BlockedClaim(
        claim_id="BRANCH_PROTECTION_ENABLED",
        description="Branch protection rule activation claim",
        rationale="M3 does not activate branch protection. Requires separate governance PR.",
        enforcement="HARD_BLOCK",
    ),
    "ARTIFACT_ATTESTATION_ENABLED": BlockedClaim(
        claim_id="ARTIFACT_ATTESTATION_ENABLED",
        description="Artifact attestation or provenance claim activation",
        rationale="M3 does not enable attestation features. Requires M4+ governance.",
        enforcement="HARD_BLOCK",
    ),
    "UNCONDITIONAL_PASS": BlockedClaim(
        claim_id="UNCONDITIONAL_PASS",
        description="Unconditional pass verdict",
        rationale="M3 verdicts are conditional: PASS_M3_CANDIDATE, PARTIAL_M3, FAIL_M3, TEMP_CLOSED_M3 only.",
        enforcement="HARD_BLOCK",
    ),
    "FINAL_PASS": BlockedClaim(
        claim_id="FINAL_PASS",
        description="Final acceptance or production pass",
        rationale="M3 is candidate-only. No final pass verdict permitted.",
        enforcement="HARD_BLOCK",
    ),
    "WORKFLOW_ACTIVATED": BlockedClaim(
        claim_id="WORKFLOW_ACTIVATED",
        description="Active GitHub Actions workflow activation",
        rationale="M3 uses .template.yml only. Active workflows require SHA pinning WI completion.",
        enforcement="HARD_BLOCK",
    ),
}


def is_claim_blocked(claim_id: str) -> bool:
    """
    Check if a claim is permanently blocked.
    
    Args:
        claim_id: The claim identifier string
        
    Returns:
        True if the claim is permanently blocked, False otherwise
    """
    return claim_id in BLOCKED_CLAIMS_REGISTRY


def get_blocked_claim_details(claim_id: str) -> Optional[BlockedClaim]:
    """
    Retrieve detailed information about a blocked claim.
    
    Args:
        claim_id: The claim identifier string
        
    Returns:
        BlockedClaim object if found, None otherwise
    """
    return BLOCKED_CLAIMS_DETAILS.get(claim_id)
