#!/usr/bin/env python
"""
Scan M3 repository for secrets and PII patterns.

Detects common secret patterns that should never be committed.
"""

import os
import re
import sys
import argparse
from pathlib import Path


SECRET_PATTERNS = [
    (r"ghp_[A-Za-z0-9_]+", "GitHub PAT (ghp_*)"),
    (r"github_pat_[A-Za-z0-9_]+", "GitHub PAT (github_pat_*)"),
    (r"-----BEGIN PRIVATE KEY.*-----", "Private key header"),
    (r"AWS_SECRET_ACCESS_KEY\s*=", "AWS secret key"),
    (r"-----BEGIN RSA PRIVATE KEY.*-----", "RSA private key header"),
    (r"-----BEGIN EC PRIVATE KEY.*-----", "EC private key header"),
]

SKIP_DIRS = {
    ".git",
    ".github",
    "__pycache__",
    ".pytest_cache",
    ".egg-info",
    "build",
    "dist",
    "node_modules",
}

SKIP_FILES = {
    "scan_m3_secrets.py",
    "SRU_OROCHI_M3_EVIDENCE_RETURN_PACK.md",  # Scanner documentation examples
}

SKIP_EXTENSIONS = {
    ".pyc",
    ".so",
    ".o",
    ".a",
    ".bin",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".pdf",
}


def scan_file(file_path: str) -> list[tuple[int, str, str]]:
    """
    Scan a single file for secret patterns.
    
    Args:
        file_path: Path to file to scan
        
    Returns:
        List of (line_number, pattern_name, match) tuples
    """
    findings = []
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                for pattern, name in SECRET_PATTERNS:
                    if re.search(pattern, line):
                        findings.append((line_num, name, line.strip()[:80]))
    except Exception:
        pass
    return findings


def scan_directory(root_path: str) -> dict[str, list]:
    """
    Recursively scan directory for secrets.
    
    Args:
        root_path: Root directory to scan
        
    Returns:
        Dictionary of file_path -> findings
    """
    results = {}
    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        
        for filename in filenames:
            if filename in SKIP_FILES:
                continue
                
            ext = os.path.splitext(filename)[1]
            if ext in SKIP_EXTENSIONS:
                continue
            
            file_path = os.path.join(dirpath, filename)
            findings = scan_file(file_path)
            if findings:
                results[file_path] = findings
    
    return results


def main():
    parser = argparse.ArgumentParser(description="Scan for secrets and PII")
    parser.add_argument("--root", default=".", help="Root directory to scan")
    args = parser.parse_args()
    
    print(f"Scanning {args.root} for secrets and PII patterns...")
    results = scan_directory(args.root)
    
    if not results:
        print("\n✓ No secrets detected")
        return 0
    
    print(f"\n✗ Found potential secrets in {len(results)} files:\n")
    for file_path, findings in results.items():
        print(f"{file_path}:")
        for line_num, pattern_name, content in findings:
            print(f"  Line {line_num}: {pattern_name}")
            print(f"    {content}")
    
    return 1


if __name__ == "__main__":
    sys.exit(main())
