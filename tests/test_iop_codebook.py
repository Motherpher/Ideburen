import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "research" / "partnerskap-iop"

def test_codebook_v1_stable_ids_and_rules():
    with (BASE / "codebook/CODEBOOK-v1.0.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = {r["code"] for r in rows}
    previous = {f"D{d}.{i:02}" for d, n in enumerate([12,18,13,12,12,12,12,14],1) for i in range(1,n+1)}
    assert len(rows) == len(ids) == 120
    assert len(previous) == 105 and previous <= ids
    assert len(ids - previous) == 15
    assert all(r["inclusion_rule"].strip() and r["exclusion_rule"].strip() for r in rows)

def test_wp03_historical_receipt_conserves_assertions():
    q = json.loads((BASE / "pilot/WP03-QA-RECEIPT.json").read_text(encoding="utf-8"))
    assert q["prior_assertions"] == q["retained_assertions"] + q["removed_assertions"]
    assert q["new_assertions"] == q["retained_assertions"] + q["added_assertions"]
    assert q["term_source_pairs"] == q["term_exact_document_matches"] + q["term_substring_matches"] + q["term_no_match"]
    assert q["independent_cases_completed"] == 0
    assert not q["independent_reliability_verified"]
    assert q["g1"] == q["g2"] == "HOLD"
