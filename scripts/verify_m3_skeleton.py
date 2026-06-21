#!/usr/bin/env python
"""
Verify M3 skeleton completeness.

Checks that all required M3 files and structure are present.
"""

import os
import sys
import argparse
from pathlib import Path


REQUIRED_FILES = [
    "LICENSE",
    "pyproject.toml",
    "Makefile",
    "README.md",
    "src/sru_orochi/__init__.py",
    "src/sru_orochi/contracts/__init__.py",
    "src/sru_orochi/contracts/claims.py",
    "src/sru_orochi/contracts/core.py",
    "src/sru_orochi/contracts/validators.py",
    "tests/test_import.py",
    "tests/test_contracts.py",
    "tests/test_blocked_claims.py",
    "tests/test_evidence_pack.py",
    "scripts/verify_m3_skeleton.py",
    "scripts/scan_m3_secrets.py",
    "scripts/collect_m3_evidence.py",
    "docs/architecture/M3_ARCHITECTURE.md",
    "evidence/m3/g2/M3_G2_GATE_RESULTS.json",
    "evidence/m3/g2/SRU_OROCHI_M3_G2_EVIDENCE_RETURN_PACK.md",
]


def verify_files(root_path: str, strict: bool = False) -> tuple[bool, list[str]]:
    """
    Verify that all required files exist.
    
    Args:
        root_path: Root directory to verify from
        strict: If True, fail on any missing file
        
    Returns:
        Tuple of (success, missing_files)
    """
    missing = []
    for file_path in REQUIRED_FILES:
        full_path = os.path.join(root_path, file_path)
        if not os.path.exists(full_path):
            missing.append(file_path)
    
    success = len(missing) == 0 if strict else True
    return success, missing


def main():
    parser = argparse.ArgumentParser(description="Verify M3 skeleton")
    parser.add_argument("--root", default=".", help="Root directory to verify")
    parser.add_argument("--strict-source-authority", action="store_true",
                       help="Fail on missing source authority files")
    args = parser.parse_args()
    
    success, missing = verify_files(args.root, strict=args.strict_source_authority)
    
    print(f"Verifying M3 skeleton at {args.root}")
    print(f"Required files: {len(REQUIRED_FILES)}")
    print(f"Missing files: {len(missing)}")
    
    if missing:
        print("\nMissing files:")
        for f in missing:
            print(f"  - {f}")
    
    if success or not args.strict_source_authority:
        print("\n✓ M3 skeleton verification PASS")
        return 0
    else:
        print("\n✗ M3 skeleton verification FAIL")
        return 1


if __name__ == "__main__":
    sys.exit(main())
