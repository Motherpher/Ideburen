import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POP = ROOT / "research/partnerskap-iop/population"

def read_csv(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))

def test_population_checkpoint_units_and_governance():
    q = json.loads((POP / "CHECKPOINT-v0.1.json").read_text(encoding="utf-8"))
    s, a, r, c = (q[k] for k in ("source_reference", "actor_frame", "readability", "analysis"))
    assert s["extracted_rows"] - s["famna_reported_partnerships"] == s["discrepancy"] == -1
    assert a["municipalities"] + a["regions"] == 311
    assert a["targeted_partial_municipal_regional_posts"] + a["not_individually_verified_municipal_regional_posts"] == 311
    assert r["historical_repo_readable_scoped"] + r["historical_repo_unresolved"] == r["historical_repo_candidate_records"]
    assert r["historical_repo_readable_scoped"] + r["new_scoped_agreement_documents"] == r["working_minimum_before_full_reconciliation"]
    assert c["preliminary_E2_PA_observations"] == 8 * r["new_scoped_agreement_documents"]
    assert c["fully_verified_new_codebook_profiles"] == 0
    assert r["final_readable_population"] is None and not q["programme_complete"]
    assert not q["background_execution"] and q["requests_sent"] == 0
    assert q["governance"]["G2B"] == "HOLD" and not q["governance"]["raw_empirical_git"]

def test_work_register_and_source_foreign_keys():
    work = read_csv(POP / "WORK-REGISTER.csv")
    assert {r["wp_id"] for r in work} == {f"POP{i:02}" for i in range(1, 10)}
    assert len(work) == 9 and all(r["acceptance"] for r in work)
    issues = read_csv(POP / "OPEN-ISSUES.csv")
    assert len(issues) == len({r["issue_id"] for r in issues})
    assert all(r["status"] == "OPEN" for r in issues)
    links = read_csv(POP / "SOURCE-LINKS-v0.1.csv")
    ids = {r["source_id"] for r in read_csv(ROOT / "manifests/source_registry_v1.csv")}
    assert len(links) == len({r["checkpoint_locator"] for r in links}) == 20
    assert all(r["source_id"] in ids for r in links)
    annex = [r for r in links if r["scope"] == "dependent_annex"]
    assert len(annex) == 3 and all(r["dependent_on"] == "POP-N005" for r in annex)
    assert sum(r["scope"] == "scoped_agreement" for r in links) == 7
    assert sum(r["scope"] == "pending_body" for r in links) == 7
