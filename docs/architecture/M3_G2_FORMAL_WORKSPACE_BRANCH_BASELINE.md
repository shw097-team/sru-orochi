# M3-G2: Formal Workspace Branch Baseline

**Phase**: M3-G2 (Formal Workspace Separation + Branch Hygiene + Bootstrap Staging)  
**Date**: 2026-06-21T06:33:00Z UTC  
**Workspace**: `/workspaces/sru-orochi-formal/`  
**Repository**: `shw097-team/sru-orochi` (public)  
**Visibility**: PUBLIC  

---

## 1. Current Formal Repository State

### Remote & Branch Configuration

```yaml
remote_name: origin
remote_url: https://github.com/shw097-team/sru-orochi.git
current_branch: m3/dedicated-repo-bootstrap-1782023590
main_branch_head: 764780a (chore(m3-g1): record formal repo provenance decision)
working_tree: clean (no uncommitted changes)
```

### Repository Content (M3-G1-R2 Provenance Only)

**Tracked Files (3 total)**:
1. `README.md` (created M3-G1-R2)
2. `docs/architecture/M3_REPO_BOOTSTRAP_DECISION.md` (created M3-G1-R2)
3. `evidence/m3/g1/SRU_OROCHI_M3_G1_R2_REPO_PROVENANCE_NOTE.md` (created M3-G1-R2)

**Status**: Provenance-only repository. No implementation skeleton, no CI pipelines, no Docker/devcontainer, no tests, no workflows.

**Key Invariant**: Main branch remains provenance-only and untouched by M3-G2 execution. All M3-G2 work is isolated to feature branch.

---

## 2. Workspace Separation Verification

### Formal Workspace Isolation

```yaml
formal_workspace: /workspaces/sru-orochi-formal/
old_omoc_workspace: /workspaces/omoc-wt-full/ (read-only, evidence trail only)
separation_method: File system sibling directories
git_isolation: Separate .git/ directories (no history cross-contamination)
remote_isolation: Formal repo connected to shw097-team/sru-orochi only
```

### Old OMOC Workspace Status (Reference Only)

**Evidence trail location**: `/workspaces/omoc-wt-full/evidence/m3/g1/`

Evidence artifacts preserved from M3-G0, M3-G1, M3-G1-R1, M3-G1-R2:
- `SRU_OROCHI_M3_G0_EVIDENCE_RETURN_PACK.md`
- `SRU_OROCHI_M3_G1_EVIDENCE_RETURN_PACK.md`
- `SRU_OROCHI_M3_G1_R1_EVIDENCE_RETURN_PACK.md` (collision audit, 529 lines)
- `SRU_OROCHI_M3_G1_R1_COLLISION_AUDIT.json`
- `M3_G1_R1_GATE_RESULTS.json`
- `M3_G1_R1_COLLISION_REPO_INVENTORY.tsv`
- `M3_G1_R2_COMMAND_LOGS.md`
- `SRU_OROCHI_M3_G1_R2_EVIDENCE_RETURN_PACK.md`

**Access**: Read-only reference. No old OMOC content is copied into formal repo.

---

## 3. M3-G2 Feature Branch Hygiene

### Feature Branch Specification

```yaml
branch_name: m3/dedicated-repo-bootstrap-1782023590
branch_base: main (764780a provenance commit)
branch_protection: NONE (per M3-G2 constraints: no branch protection in G2)
allowed_writes: Feature branch only (NOT main)
write_scope: docs/architecture/*, docs/handoff/*, evidence/m3/g2/*
forbidden_writes: 
  - Skeleton files (src/**, tests/**, pyproject.toml, etc.)
  - CI/CD files (.github/workflows/**, .devcontainer/**, Dockerfile, etc.)
  - Old OMOC content (STEP0/STEP1/M2 reruns, old history)
```

### Commit Strategy

- **Atomic commits**: Each logical change (docs creation, inventory generation) in separate commit
- **Clean history**: No squashing or rebasing (preserve audit trail)
- **Signed commits**: Not required in G2
- **Commit messages**: Descriptive, referencing gate completion (e.g., "feat(m3-g2): create baseline docs for formal workspace")

---

## 4. Blocked Claims & Constraints

### NO Claims in M3-G2

The following claims are explicitly FORBIDDEN in M3-G2 and must NOT be declared:

| Claim | Reason |
|-------|--------|
| `RUNTIME_PASS` | No runtime implementation in G2 |
| `CI_PASS` | No CI/CD pipelines in G2 |
| `DEPLOYED` | No deployment in G2 |
| `PRODUCTION_PASS` | No production validation in G2 |
| `TOOLCHAIN_ADOPTED` | No toolchain integration in G2 |
| `SELF_PASS` | No self-tests in G2 |
| `BRANCH_PROTECTION_ENABLED` | Branch protection forbidden (per constraints) |
| `ARTIFACT_ATTESTATION_ENABLED` | Artifact attestation forbidden (per constraints) |

### Inherited Constraints (From M3-G0-R3 → M3-G1-R2)

- **NO STEP0 rerun** (STEP0 completed in previous lifecycle)
- **NO STEP1 rerun** (STEP1 completed in previous lifecycle)
- **NO M2 rerun** (M2 completed in previous lifecycle)
- **NO M2 R6 inheritance** (old M2 patterns not applicable to M3 formal repo)
- **NO old OMOC repo mutation** (old OMOC repo deleted as intended during M3-G1-R2)
- **NO old OMOC history push** (must maintain separation, no old commits in formal repo)

---

## 5. M3-G2 Execution Scope

### What M3-G2 Does

1. **Branch hygiene**: Create feature branch (m3/dedicated-repo-bootstrap-*)
2. **Documentation**: Create baseline docs describing current state & guardrails
3. **Handoff preparation**: Create M3-G3 entry conditions and forward guidance
4. **Evidence inventory**: Generate file SHA256 inventory for audit trail
5. **Gate verification**: Execute all M3-G2 gates (G2-00 through G2-07)

### What M3-G2 Does NOT Do

1. **Skeleton implementation**: No src/, tests/, pyproject.toml, etc.
2. **CI/CD setup**: No .github/workflows/, devcontainer, Docker, branch protection
3. **Deployment**: No production deployment, no artifact attestation
4. **Testing**: No pytest, unittest, or test framework activation
5. **Old OMOC migration**: No copying of STEP0/STEP1/M2 content or old history

---

## 6. Repository Structure (Current + M3-G2 Additions)

```
sru-orochi/
├── README.md (from M3-G1-R2)
├── docs/
│   ├── architecture/
│   │   ├── M3_REPO_BOOTSTRAP_DECISION.md (from M3-G1-R2)
│   │   ├── M3_G2_FORMAL_WORKSPACE_BRANCH_BASELINE.md (NEW, G2-03)
│   │   └── [M3-G3 skeleton structure: TBD by M3-G3 handoff]
│   └── handoff/
│       └── M3_G2_TO_G3_HANDOFF.md (NEW, G2-03)
├── evidence/
│   └── m3/
│       ├── g1/
│       │   └── SRU_OROCHI_M3_G1_R2_REPO_PROVENANCE_NOTE.md (from M3-G1-R2)
│       └── g2/
│           ├── M3_G2_COMMAND_LOGS.md (NEW, G2-00)
│           ├── M3_G2_FILE_INVENTORY_SHA256.tsv (NEW, G2-04)
│           ├── M3_G2_GATE_RESULTS.json (NEW, G2-06)
│           └── SRU_OROCHI_M3_G2_EVIDENCE_RETURN_PACK.md (NEW, G2-07)
└── [skeleton structure: deferred to M3-G3]
```

**Invariant**: Main branch contains ONLY provenance markers (README + M3_REPO_BOOTSTRAP_DECISION + M3_G1_R2_REPO_PROVENANCE_NOTE). Feature branch adds docs + evidence. At M3-G2 completion, feature branch is pushed; main remains untouched.

---

## 7. Formal Repo Phase Lifecycle

### M3-G0-R3: Evidence Packaging ✅ COMPLETE
- Packaged STEP0/STEP1/M2 evidence into single evidence return pack
- Established baseline for M3 lifecycle

### M3-G1: Initial Repo Provenance ✅ COMPLETE
- Identified formal repo owner (shw097-team)
- Detected collision (existing private repo with OMOC pollution)
- Recommended DELETE_RECREATE strategy

### M3-G1-R1: Collision Audit ✅ COMPLETE
- Quarantined collision repo for audit
- Classified as OMOC_POLLUTED (not suitable for formal project)
- All gates passed

### M3-G1-R2: Delete/Recreate Fresh Public Repo ✅ COMPLETE
- Deleted old OMOC-polluted repo
- Created fresh empty public repo (764780a provenance commit)
- Established formal workspace isolation

### M3-G2: Formal Workspace Branch Baseline 🔄 IN PROGRESS
- Current phase: Create branch hygiene, baseline docs, evidence inventory
- Status: Setting up feature branch for M3-G3 handoff

### M3-G3: Minimal Core Skeleton ⏳ PENDING
- Next phase: Implement minimal skeleton (pyproject.toml, src/, tests/, etc.)
- Entry condition: M3-G2 evidence pack complete + feature branch pushed

---

## 8. Next Steps (M3-G3 Entry Conditions)

**M3-G3 will proceed when**:

1. ✅ M3-G2 evidence return pack generated (G2-07)
2. ✅ M3-G2 feature branch committed and pushed (G2-05)
3. ✅ All M3-G2 gates (G2-00 through G2-07) pass
4. ✅ Main branch remains provenance-only (no M3-G2 writes to main)
5. ✅ No old OMOC content copied into formal repo
6. ✅ No skeleton files created in M3-G2 (deferred to M3-G3)

**M3-G3 Responsibility**:
- Build minimal implementation skeleton (pyproject.toml, src/, tests/, contract validators)
- Create blocked-claims tests (verify NO claims declared in G2)
- Establish test infrastructure (pytest, type checking, linting)
- Prepare for M3-G4+ phases (Docker, CI workflows, deployment)

---

## 9. Verification Commands (For Reviewers)

### Verify Formal Repo State
```bash
cd /workspaces/sru-orochi-formal
git log --oneline -5
git remote -v
git branch -v
git status
find . -type f -not -path './.git/*' | sort
```

### Verify Branch Isolation
```bash
git show main:docs/architecture/ | wc -l  # Should list M3_REPO_BOOTSTRAP_DECISION only
git show m3/dedicated-repo-bootstrap-*:docs/architecture/ | wc -l  # Should include G2-03 docs
```

### Verify No OMOC Pollution
```bash
grep -r "STEP0\|STEP1\|M2\|omoc\|OMOC" /workspaces/sru-orochi-formal --include="*.md" --include="*.json"
# Expected: No matches (or only in evidence/m3/g1/ provenance note)
```

### Verify Evidence Completeness
```bash
ls -la /workspaces/sru-orochi-formal/evidence/m3/g2/
# Expected: M3_G2_COMMAND_LOGS.md, M3_G2_FILE_INVENTORY_SHA256.tsv, M3_G2_GATE_RESULTS.json, SRU_OROCHI_M3_G2_EVIDENCE_RETURN_PACK.md
```

---

## 10. Exit Criteria (M3-G2 Complete)

**All M3-G2 gates must PASS**:

- [✓/✗] **G2-00**: Command logs created and timestamped
- [✓/✗] **G2-01**: Formal repo readback verified (3 provenance files on main)
- [✓/✗] **G2-02**: Feature branch created and checked out
- [✓/✗] **G2-03**: Baseline docs created (2 files: baseline + handoff)
- [✓/✗] **G2-04**: File inventory with SHA256 generated
- [✓/✗] **G2-05**: Feature branch committed and pushed to origin
- [✓/✗] **G2-06**: Gate results JSON generated
- [✓/✗] **G2-07**: Evidence return pack generated

**Final Verdict**: When all gates PASS → **M3_G2_FORMAL_WORKSPACE_BRANCH_READY_CANDIDATE**

---

**Document Version**: 1.0  
**Document Date**: 2026-06-21T06:33:00Z UTC  
**Phase**: M3-G2 Formal Workspace Bootstrap  
**Status**: DRAFT (completing during M3-G2 execution)
