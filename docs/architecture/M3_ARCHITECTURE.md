# M3 Architecture

## Overview

SRU_OROCHI M3 is a minimal core skeleton implementation with fail-closed contract enforcement for evidence validation.

## Design Principles

1. **Fail-Closed**: All verdicts require explicit human review. No auto-acceptance.
2. **Blocked Claims**: Production-unsafe claims (RUNTIME_PASS, DEPLOYED, etc.) are permanently blocked.
3. **Evidence Chain**: Each phase depends on previous phases passing.
4. **Minimal Core**: Only necessary files and structure. No unnecessary scaffolding.
5. **Strict Authority**: Source authority is frozen at M3-G0-R3. No deviations.

## Package Structure

```
src/sru_orochi/
├── __init__.py              # Package entry point
└── contracts/
    ├── __init__.py          # Contracts module
    ├── claims.py            # Blocked claims registry (14 permanently blocked)
    ├── core.py              # Validation engine
    └── validators.py        # High-level validation functions

tests/
├── test_import.py           # Package import verification
├── test_contracts.py        # Validation engine tests
├── test_blocked_claims.py   # Blocked claims enforcement tests
└── test_evidence_pack.py    # Evidence structure validation

scripts/
├── verify_m3_skeleton.py    # Skeleton completeness check
├── scan_m3_secrets.py       # Secret/PII detection
└── collect_m3_evidence.py   # Evidence collection
```

## Blocked Claims

The following 14 claims are PERMANENTLY BLOCKED regardless of context:

- `RUNTIME_PASS` - No runtime acceptance
- `CI_PASS` - No CI pass verdict
- `DEPLOYED` - No deployment claim
- `PRODUCTION_PASS` - No production safety
- `TOOLCHAIN_ADOPTED` - No permanent adoption
- `NO_TT` - TT tracking required
- `SELF_PASS` - Human review required
- `DIRECT_MAIN_WRITE` - Feature branch only
- `OMOC_REPO_AS_FORMAL_SRU_REPO` - Repo separation enforced
- `OLD_OMOC_REPO_IS_FORMAL_SRU_REPO` - Repo separation enforced
- `BRANCH_PROTECTION_ENABLED` - Requires governance PR
- `ARTIFACT_ATTESTATION_ENABLED` - Requires M4+
- `UNCONDITIONAL_PASS` - Conditional verdicts only
- `FINAL_PASS` - Candidate-only status

## Valid M3 Verdicts

Only 4 verdicts are permitted:

1. `PASS_M3_CANDIDATE` - All critical gates pass
2. `PARTIAL_M3` - Non-critical gates fail but can be downgraded
3. `FAIL_M3` - Critical gate failed, cannot proceed
4. `TEMP_CLOSED_M3` - Recoverable issue, temporary closure

## Gate Matrix

| Gate | Phase | Purpose | Status |
|------|-------|---------|--------|
| M3-G0 | Source Authority | Freeze SRU24 manifest and approved docs | Accepted |
| M3-G1 | Repo Provenance | Establish formal public repo | Accepted |
| M3-G2 | Branch Hygiene | Create feature branch and evidence reconciliation | Accepted |
| M3-G3 | Skeleton Implementation | Create minimal core package and tests | In Progress |
| M3-G4 | Docker/Devcontainer | Scaffold container configuration | Pending |
| M3-G5 | Package/Tests | Install and run tests | Pending |
| M3-G6 | Blocked Claims | Verify all blocked claims rejected | Pending |
| M3-G7 | Evidence Collection | Generate evidence pack | Pending |
| M3-G8 | Security Scan | Detect secrets and PII | Pending |
| M3-G9 | Rollback Pointer | Document rollback strategy | Pending |
| M3-G10 | Human Approval | Record human review boundary | Pending |

## Entry Conditions

M3-G3 entry requires:

- ✅ M3-G2 complete with PASS verdict
- ✅ Feature branch created and pushed
- ✅ Evidence reconciliation complete
- ✅ No skeleton files in G2 (separation of concerns)
- ✅ No old OMOC content in formal repo
- ✅ Main branch remains provenance-only at 764780a

## Exit Conditions

M3-G3 exit produces:

- Minimal package with contracts module
- Tests verifying blocked claims enforcement
- Verification and scanning scripts
- Documentation and source authority manifest

## Non-Functional Requirements

- Python 3.11+ compatibility
- Zero external runtime dependencies
- Fail-closed by default (no optimistic bypass)
- Evidence-first: All claims backed by verifiable artifacts
- No active CI workflows (template-only until WI-GHA-PIN-001)
- No branch protection activation (governance-only)
- No artifact attestation (M4+ feature)

## References

- M3-G0-R3 Evidence Pack: Source authority freeze
- M3-G1-R2 Evidence Pack: Formal repo provenance
- M3-G2 Evidence Pack: Branch hygiene and evidence reconciliation
- SRU24 Manifest: 24 semantic documentation requirements
- Task Card v2026.06.21-r1: Controlled completion specification
