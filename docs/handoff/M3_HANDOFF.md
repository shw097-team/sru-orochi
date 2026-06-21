# M3 to M4 Handoff Contract

## Status

This document defines the handoff contract from M3 candidate evaluation to M4 implementation.

## M3 Verdict

Final M3 verdict will be one of:

- ✅ `PASS_M3_CANDIDATE` - All critical gates pass, candidate ready for M4 intake
- ⚠️ `PARTIAL_M3` - Non-critical gates fail but documented and downgraded appropriately
- ❌ `FAIL_M3` - Critical gate failed, cannot proceed to M4
- 🔒 `TEMP_CLOSED_M3` - Recoverable issue found; repair and retry required

**NO OTHER VERDICTS PERMITTED** - including FINAL_PASS, RUNTIME_PASS, DEPLOYED, or any blocked claim.

## M3 Exit Requirements (for PASS or PARTIAL)

Before M4 intake, M3 must deliver:

### 1. Evidence Pack
- `evidence/SRU_OROCHI_M3_EVIDENCE_RETURN_PACK.md` with:
  - Cover card and mission statement
  - Authority stack readback (G0-G2 baselines)
  - Generated file tree and SHA256 inventory
  - Blocked claims negative test results
  - Security/secret scan results
  - TT/CR ledger (all discovered issues)
  - Final verdict section
  - Human approval boundary (no self-pass)

### 2. Gate Results
- `evidence/gate_results.json` with:
  - All 11 M3 gates (G0-G10) with status
  - Pass/fail criteria for each gate
  - Downgrade justifications (for non-critical gates)
  - No blocked claims in any gate status

### 3. Source Code
- `src/sru_orochi/` package with:
  - Fail-closed contracts module
  - 14 permanently blocked claims
  - Validation engine and functions
  - No production features (scaffolding only)
  
### 4. Tests and Verification
- `tests/` directory with:
  - Import verification (package loads)
  - Blocked claims enforcement (all 14 rejected)
  - Contract validation tests
  - Evidence structure validation
  - All tests PASS or documented EXPECTED_FAILURES

### 5. Documentation
- Architecture overview
- SRU24 source authority manifest (24 items, all frozen at G0-R3)
- Blocked claims registry with rationale
- Rollback strategy and pointer

## M3 Constraints (HARD BLOCKS)

M4 must verify that M3 adhered to:

- [ ] ✅ No STEP0/STEP1/M2 rerun
- [ ] ✅ No old OMOC history pushed to formal repo
- [ ] ✅ No direct main branch writes
- [ ] ✅ Main branch remains at 764780a (provenance-only)
- [ ] ✅ Feature branch created and pushed
- [ ] ✅ No active CI workflows (template-only)
- [ ] ✅ No branch protection activation
- [ ] ✅ No artifact attestation activation
- [ ] ✅ No runtime/CI/deploy/production/final pass claims
- [ ] ✅ All blocked claims rejected in tests
- [ ] ✅ Evidence chain valid (G0→G1→G2→...→G10)

## M4 Entry Conditions

M4 can proceed ONLY IF:

1. **M3 Verdict** is `PASS_M3_CANDIDATE` or `PARTIAL_M3` (with acceptable downgrades)
2. **Evidence Pack** is present and structured correctly
3. **Blocked Claims** section shows all 14 permanently blocked
4. **Tests** pass (import, contracts, blocked claims)
5. **Gate Results** show PASS or accepted PARTIAL/TEMP_CLOSED status
6. **Human Approval** section recorded (no self-pass)
7. **No constraint violations** detected

## M4 Responsibilities

If M3 hands off candidate, M4 must:

1. Verify all entry conditions met
2. Collect additional evidence (Docker, full test suite, CI)
3. Perform security audit and dependency scan
4. Generate M4 evidence pack
5. Recommend M4 verdict: PASS_M4_CANDIDATE, PARTIAL_M4, or FAIL_M4

## Blocked Claims M4 Cannot Override

Even with M4 approval, these remain blocked:

- RUNTIME_PASS (No runtime acceptance)
- CI_PASS (No CI verdict)
- DEPLOYED (No deployment claim)
- PRODUCTION_PASS (No production safety)
- FINAL_PASS (No final acceptance)
- SELF_PASS (Human review required)
- DIRECT_MAIN_WRITE (Feature branch only)
- And 7 others (see blocked claims registry)

## Rollback Strategy

If M4 rejects candidate or issues emerge:

1. Do NOT merge feature branch to main
2. Delete feature branch if unacceptable
3. Document issues in evidence/m3/final/TT_CR_LEDGER.md
4. Return to M3 for repair loop
5. Re-run M3 with same constraints and verdict criteria

## Timeline

- M3 Deadline: Candidate evidence pack ready for review
- M4 Intake: Human reviewer evaluates M3 candidate
- M4 Execution: Full verification and additional testing
- M4 Evidence: Includes M3 baseline + M4 additional verification
- M4 Verdict: Final determination on go/no-go to implementation

## Approval Signature

This handoff contract requires explicit human approval BEFORE M4 intake.

```
Reviewed by: [Human Reviewer]
Organization: [Team/Organization]
Date: [ISO 8601 Date]
Verdict: [PASS_M3_CANDIDATE / PARTIAL_M3 / FAIL_M3 / TEMP_CLOSED_M3]
```

**Until signed, M3 candidate is NOT ready for M4.**
