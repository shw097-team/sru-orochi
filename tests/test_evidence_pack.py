"""
Test: Evidence pack structure and validation.
"""

import pytest
import json
import os


def test_evidence_m3_g2_gate_results_exists():
    """Test that M3-G2 gate results JSON exists."""
    path = "evidence/m3/g2/M3_G2_GATE_RESULTS.json"
    assert os.path.exists(path), f"Missing {path}"


def test_evidence_m3_g2_gate_results_valid_json():
    """Test that M3-G2 gate results is valid JSON."""
    path = "evidence/m3/g2/M3_G2_GATE_RESULTS.json"
    with open(path, 'r') as f:
        data = json.load(f)
    assert isinstance(data, dict)
    assert "gates" in data
    assert "summary" in data


def test_evidence_m3_g2_return_pack_exists():
    """Test that M3-G2 evidence return pack exists."""
    path = "evidence/m3/g2/SRU_OROCHI_M3_G2_EVIDENCE_RETURN_PACK.md"
    assert os.path.exists(path), f"Missing {path}"


def test_evidence_m3_g2_command_logs_exists():
    """Test that M3-G2 command logs exist."""
    path = "evidence/m3/g2/M3_G2_COMMAND_LOGS.md"
    assert os.path.exists(path), f"Missing {path}"


def test_evidence_m3_g2_file_inventory_exists():
    """Test that M3-G2 file inventory exists."""
    path = "evidence/m3/g2/M3_G2_FILE_INVENTORY_SHA256.tsv"
    assert os.path.exists(path), f"Missing {path}"


def test_m3_g2_verdict_is_acceptable():
    """Test that M3-G2 verdict is acceptable (not blocked claims)."""
    path = "evidence/m3/g2/M3_G2_GATE_RESULTS.json"
    with open(path, 'r') as f:
        data = json.load(f)
    
    verdict = data.get("verdict", "")
    blocked_verdicts = {
        "FINAL_PASS", "RUNTIME_PASS", "CI_PASS", "DEPLOYED",
        "PRODUCTION_PASS", "TOOLCHAIN_ADOPTED", "SELF_PASS",
    }
    assert verdict not in blocked_verdicts, f"G2 verdict is blocked claim: {verdict}"
