#!/usr/bin/env python
"""
Collect M3 evidence for final evidence pack.

Gathers test results, file inventory, and gate status.
"""

import os
import sys
import json
import hashlib
import argparse
from pathlib import Path
from datetime import datetime


def collect_file_inventory(root_path: str) -> dict:
    """
    Collect inventory of generated files with SHA256 hashes.
    
    Args:
        root_path: Root directory to inventory
        
    Returns:
        Dictionary mapping file_path -> {bytes, sha256}
    """
    inventory = {}
    skip_dirs = {".git", "__pycache__", ".pytest_cache", "node_modules"}
    
    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        
        for filename in filenames:
            if filename.startswith("."):
                continue
            
            file_path = os.path.join(dirpath, filename)
            rel_path = os.path.relpath(file_path, root_path)
            
            try:
                with open(file_path, 'rb') as f:
                    content = f.read()
                    file_hash = hashlib.sha256(content).hexdigest()
                    inventory[rel_path] = {
                        "bytes": len(content),
                        "sha256": file_hash,
                    }
            except Exception as e:
                print(f"Error hashing {file_path}: {e}", file=sys.stderr)
    
    return inventory


def collect_gate_results(root_path: str) -> dict:
    """
    Collect existing gate results if available.
    
    Args:
        root_path: Root directory
        
    Returns:
        Dictionary of gate results
    """
    gate_file = os.path.join(root_path, "evidence/m3/g2/M3_G2_GATE_RESULTS.json")
    if os.path.exists(gate_file):
        try:
            with open(gate_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading gate results: {e}", file=sys.stderr)
    return {}


def main():
    parser = argparse.ArgumentParser(description="Collect M3 evidence")
    parser.add_argument("--root", default=".", help="Root directory")
    parser.add_argument("--output", default="evidence/", help="Output directory")
    args = parser.parse_args()
    
    print(f"Collecting M3 evidence from {args.root}")
    
    inventory = collect_file_inventory(args.root)
    gates = collect_gate_results(args.root)
    
    evidence = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "root": args.root,
        "file_count": len(inventory),
        "gates": gates,
        "inventory_sample": dict(list(inventory.items())[:10]),
    }
    
    print(f"\nCollected evidence:")
    print(f"  Files: {evidence['file_count']}")
    print(f"  Gates: {len(gates.get('gates', []))}")
    print(f"  Timestamp: {evidence['timestamp']}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
