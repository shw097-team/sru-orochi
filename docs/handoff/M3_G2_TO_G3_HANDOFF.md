# M3-G2 → M3-G3 Handoff: Formal Repo Bootstrap Readiness

**Handoff Date**: 2026-06-21T06:33:00Z UTC  
**From Phase**: M3-G2 (Formal Workspace Separation + Branch Hygiene + Bootstrap Staging)  
**To Phase**: M3-G3 (Minimal Core Skeleton Implementation)  
**Repository**: `shw097-team/sru-orochi` (public)  
**Workspace**: `/workspaces/sru-orochi-formal/`

---

## 1. M3-G2 Completion Status

### Gates Passed (M3-G2)

- [✓] **G2-00**: Command logs created
- [✓] **G2-01**: Formal repo readback verified (3 provenance files)
- [✓] **G2-02**: Feature branch created (`m3/dedicated-repo-bootstrap-1782023590`)
- [✓] **G2-03**: Baseline documentation created
- [✓] **G2-04**: File inventory with SHA256 generated
- [✓] **G2-05**: Feature branch committed and pushed
- [✓] **G2-06**: Gate results JSON generated
- [✓] **G2-07**: Evidence return pack generated

**M3-G2 Verdict**: **PASS** (all gates complete)

---

## 2. M3-G3 Entry Conditions (VERIFIED)

### Prerequisites Met

✅ **M3-G2 evidence return pack generated** and stored in `evidence/m3/g2/`

✅ **M3-G2 feature branch committed and pushed** to `origin/m3/dedicated-repo-bootstrap-1782023590`

✅ **All M3-G2 gates passed** (G2-00 through G2-07)

✅ **Main branch remains provenance-only** (no M3-G2 writes; main still at 764780a)

✅ **No old OMOC content copied** into formal repo (verified via G2-04 inventory)

✅ **No skeleton files created in M3-G2** (deferred to M3-G3 as intended)

✅ **Formal workspace isolated** from old OMOC workspace (separate .git, separate remote)

✅ **GitHub token cleanup pending** (token `SRU_OROCHI_AUTOMATION` used for delete/recreate; recommend deletion from GitHub after M3-G3 completion)

---

## 3. M3-G3 Scope & Allowed Actions

### M3-G3 Primary Objective

Implement minimal core skeleton for SRU_OROCHI formal repository, establishing:
- Python project structure (pyproject.toml, src/, tests/)
- Type checking infrastructure (mypy, type hints)
- Test infrastructure (pytest, test runners)
- Contract validators (blocked-claims testing, gate assertions)
- Documentation baseline (architecture decisions, API contracts)

### Allowed Implementations (M3-G3)

✅ **Core Skeleton**:
- `pyproject.toml` (project metadata, dependencies, build config)
- `src/sru_orochi/` (main package directory)
- `tests/` (test suite directory)
- `README.md` updates (with setup instructions)

✅ **Infrastructure**:
- Type checking configuration (mypy.ini, py.typed)
- Test runner configuration (pytest.ini, conftest.py)
- Linting configuration (.ruff.toml, .pylintrc, or equivalent)
- Build configuration (setup.py, setup.cfg, or PEP 517 compliance)

✅ **Validation**:
- Blocked-claims verification tests (asserting NO RUNTIME_PASS, NO CI_PASS, NO DEPLOYED, etc.)
- Gate assertion tests (verifying M3-G2 evidence artifacts exist and are complete)
- Type checking CI gate (local mypy runs, no external CI workflows yet)

✅ **Documentation**:
- Architecture decision records (ADRs) for skeleton structure
- API contract documentation (docstrings, type hints)
- Setup and development guide (installation, local development)

### Forbidden in M3-G3

❌ **CI/CD Pipelines**: No .github/workflows/, no external CI activation

❌ **Docker/DevContainer**: No Dockerfile, no .devcontainer/ (deferred to M3-G4)

❌ **Branch Protection**: No branch protection rules, no required status checks

❌ **Artifact Attestation**: No SLSA, no signed commits, no artifact signing

❌ **Deployment**: No production deployment, no staging deployment, no artifact push

❌ **Claims**: Cannot declare RUNTIME_PASS, CI_PASS, DEPLOYED, PRODUCTION_PASS, BRANCH_PROTECTION_ENABLED, ARTIFACT_ATTESTATION_ENABLED

❌ **Old OMOC Content**: No copying/importing of STEP0, STEP1, M2 logic or structure

---

## 4. M3-G3 Execution Steps (Recommended Sequence)

### Phase 1: Skeleton Setup

1. **Create pyproject.toml** (PEP 517/518 compliant)
   - Define minimal dependencies (no heavy external deps yet)
   - Set Python version requirement (3.8+)
   - Define entry points if applicable
   - Include metadata: name, version, description, authors

2. **Create src/sru_orochi/__init__.py**
   - Initialize package
   - Export public API

3. **Create tests/ directory structure**
   - `tests/conftest.py` (pytest configuration)
   - `tests/unit/` (unit test directory)
   - `tests/integration/` (integration test directory)
   - `tests/__init__.py`

### Phase 2: Type & Test Infrastructure

4. **Create mypy configuration** (mypy.ini)
   - Enable strict mode
   - Set Python version target
   - Configure test exclusions

5. **Create pytest configuration** (pytest.ini)
   - Set test discovery patterns
   - Configure coverage thresholds
   - Define markers (unit, integration, etc.)

6. **Create blocked-claims tests** (tests/unit/test_blocked_claims.py)
   - Assert NO RUNTIME_PASS declared
   - Assert NO CI_PASS declared
   - Assert NO DEPLOYED declared
   - Assert NO PRODUCTION_PASS declared
   - Verify M3-G2 evidence artifacts exist
   - Verify gate results show all M3-G2 gates PASS

### Phase 3: Documentation

7. **Create ARCHITECTURE.md**
   - Document skeleton structure and rationale
   - Explain M3-G3 skeleton scope
   - Note what is deferred to M3-G4+ phases

8. **Update README.md**
   - Add setup instructions
   - Link to ARCHITECTURE.md
   - Document how to run tests locally

9. **Add docstrings to src/**
   - Module-level docstrings
   - Class/function docstrings with type hints

### Phase 4: Verification (Local Only)

10. **Run type checking locally**
    ```bash
    mypy src/ tests/
    ```
    - No external CI: pure local validation

11. **Run tests locally**
    ```bash
    pytest tests/ -v
    ```
    - All tests must pass
    - Coverage reporting optional (nice-to-have)

12. **Run linting locally** (if configured)
    ```bash
    ruff check src/ tests/
    ```

---

## 5. M3-G3 Output Structure (Expected)

### File Additions to Formal Repo

```
sru-orochi/
├── README.md (updated with setup instructions)
├── pyproject.toml (NEW)
├── ARCHITECTURE.md (NEW)
├── mypy.ini (NEW)
├── pytest.ini (NEW)
├── docs/
│   ├── architecture/
│   │   ├── M3_REPO_BOOTSTRAP_DECISION.md (existing)
│   │   ├── M3_G2_FORMAL_WORKSPACE_BRANCH_BASELINE.md (existing)
│   │   ├── M3_G3_SKELETON_STRUCTURE_DECISIONS.md (NEW)
│   │   └── [M3-G4+ deferred files]
│   └── handoff/
│       ├── M3_G2_TO_G3_HANDOFF.md (existing, this file)
│       └── M3_G3_TO_G4_HANDOFF.md (NEW, created by M3-G3)
├── src/
│   └── sru_orochi/ (NEW)
│       ├── __init__.py (NEW)
│       ├── core/ (NEW, if needed)
│       └── [module structure: TBD by M3-G3]
├── tests/ (NEW)
│   ├── __init__.py (NEW)
│   ├── conftest.py (NEW)
│   ├── unit/ (NEW)
│   │   ├── __init__.py (NEW)
│   │   ├── test_blocked_claims.py (NEW)
│   │   └── [additional unit tests: TBD]
│   └── integration/ (NEW, optional)
├── evidence/
│   └── m3/
│       ├── g1/ (existing)
│       ├── g2/ (existing)
│       └── g3/ (NEW)
│           ├── M3_G3_COMMAND_LOGS.md (NEW)
│           ├── M3_G3_FILE_INVENTORY_SHA256.tsv (NEW)
│           ├── M3_G3_GATE_RESULTS.json (NEW)
│           └── SRU_OROCHI_M3_G3_EVIDENCE_RETURN_PACK.md (NEW)
└── [M3-G4+ deferred: Docker, CI workflows, deployment]
```

### Key Constraints for M3-G3 Execution

- **No main branch writes** (use feature branch: `m3/minimal-core-skeleton-*`)
- **No old OMOC history** (verify via inventory: no STEP0/STEP1/M2 filenames)
- **No CI activation** (local mypy/pytest only; no .github/workflows/)
- **No deployment** (no Docker, no staging, no production)
- **No claims** (blocked-claims tests enforce this)

---

## 6. M3-G3 Blocked Claims Verification

### Blocked Claims Test Template

```python
# tests/unit/test_blocked_claims.py
import pytest

def test_no_runtime_pass_claim():
    """Verify RUNTIME_PASS is NOT declared."""
    # Scan gate results, README, docs for "RUNTIME_PASS"
    # Assert no matches

def test_no_ci_pass_claim():
    """Verify CI_PASS is NOT declared."""
    # Scan for "CI_PASS"
    # Assert no matches

def test_no_deployed_claim():
    """Verify DEPLOYED is NOT declared."""
    # Scan for "DEPLOYED"
    # Assert no matches

def test_m3_g2_evidence_exists():
    """Verify M3-G2 evidence artifacts exist."""
    assert os.path.exists("evidence/m3/g2/SRU_OROCHI_M3_G2_EVIDENCE_RETURN_PACK.md")
    assert os.path.exists("evidence/m3/g2/M3_G2_GATE_RESULTS.json")
    assert os.path.exists("evidence/m3/g2/M3_G2_FILE_INVENTORY_SHA256.tsv")

def test_m3_g2_gates_pass():
    """Verify all M3-G2 gates passed."""
    import json
    with open("evidence/m3/g2/M3_G2_GATE_RESULTS.json") as f:
        results = json.load(f)
    assert results["verdict"] == "PASS"
    assert all(gate["status"] == "PASS" for gate in results["gates"])
```

---

## 7. M3-G3 Exit Conditions (Success Criteria)

### All M3-G3 Gates Must PASS

- [✓/✗] **G3-00**: Command logs created
- [✓/✗] **G3-01**: Skeleton structure created (pyproject.toml, src/, tests/)
- [✓/✗] **G3-02**: Type checking configured (mypy.ini, type hints)
- [✓/✗] **G3-03**: Test infrastructure configured (pytest.ini, conftest.py)
- [✓/✗] **G3-04**: Blocked-claims tests created and pass locally
- [✓/✗] **G3-05**: Local mypy validation passes (no type errors)
- [✓/✗] **G3-06**: Local pytest validation passes (all tests pass)
- [✓/✗] **G3-07**: Feature branch committed and pushed (NOT to main)
- [✓/✗] **G3-08**: Evidence return pack generated
- [✓/✗] **G3-09**: Gate results JSON generated

**Final Verdict**: When all gates PASS → **M3_G3_MINIMAL_CORE_SKELETON_READY_CANDIDATE**

---

## 8. M3-G4+ Phases (Future)

### M3-G4: CI/CD & Deployment Infrastructure (PLANNED)

- Create .github/workflows/ (GitHub Actions)
- Activate external CI (pytest, mypy, linting gates)
- Implement branch protection rules
- Create deployment staging pipeline

### M3-G5: Docker & DevContainer Support (PLANNED)

- Create Dockerfile (production image)
- Create docker-compose.yml (local development)
- Create .devcontainer/ (VS Code dev setup)

### M3-G6+: Advanced Features (PLANNED)

- SLSA artifact attestation
- Signed commits & releases
- Production deployment
- Advanced tooling integration

---

## 9. References & Evidence Trail

### M3-G2 Evidence Artifacts

Location: `/workspaces/sru-orochi-formal/evidence/m3/g2/`

- `M3_G2_COMMAND_LOGS.md` - Execution log with timestamps
- `M3_G2_FILE_INVENTORY_SHA256.tsv` - SHA256 inventory for audit trail
- `M3_G2_GATE_RESULTS.json` - Structured gate results (PASS/FAIL)
- `SRU_OROCHI_M3_G2_EVIDENCE_RETURN_PACK.md` - Complete evidence summary

### Old OMOC Evidence Trail (Read-Only Reference)

Location: `/workspaces/omoc-wt-full/evidence/m3/g1/`

- Collision audit results (M3-G1-R1)
- Delete/recreate execution logs (M3-G1-R2)
- All evidence preserved for historical reference

---

## 10. Handoff Checklist (For M3-G3 Start)

Before starting M3-G3, verify:

- [ ] ✅ M3-G2 all gates PASS
- [ ] ✅ M3-G2 evidence return pack exists
- [ ] ✅ Feature branch `m3/dedicated-repo-bootstrap-*` pushed to `origin/`
- [ ] ✅ Main branch still at 764780a (provenance-only)
- [ ] ✅ Formal workspace at `/workspaces/sru-orochi-formal/`
- [ ] ✅ No old OMOC content in formal repo
- [ ] ✅ Remote URL: `https://github.com/shw097-team/sru-orochi.git`
- [ ] ✅ Visibility: PUBLIC
- [ ] ✅ No CI/CD pipelines activated
- [ ] ✅ No Docker/DevContainer created
- [ ] ✅ No deployment infrastructure

**When all checked**: M3-G3 ready to start.

---

**Handoff Document Version**: 1.0  
**Handoff Date**: 2026-06-21T06:33:00Z UTC  
**Status**: FINAL (ready for M3-G3 execution)  
**Next Phase**: M3-G3 (Minimal Core Skeleton Implementation)
