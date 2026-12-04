import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POP = ROOT / "research/partnerskap-iop/population"

def read(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))

def test_frozen_population():
    freeze = json.loads((POP / "FREEZE-v1.0.json").read_text(encoding="utf-8"))
    rows = read(POP / "READABLE-REGISTER-v0.6.csv")
    sources = {r["source_id"] for r in read(ROOT / "manifests/source_registry_v1.csv")}
    assert len(rows) == len({r["record_id"] for r in rows}) == freeze["readable_working_records"] == 143
    assert len({r["source_id"] for r in rows}) == freeze["distinct_canonical_source_ids"] == 142
    assert all(r["source_id"] in sources for r in rows)
    assert sum(freeze["stage_counts"].values()) == sum(freeze["authority_scope_counts"].values()) == 143
    assert sum(freeze["analysis_status_counts"].values()) == 143
    assert sum(r["analysis_coverage"] != "NO_DOCUMENTED_STRUCTURED_SCREEN" for r in rows) == 78
    assert freeze["structured_scoped_or_rule_screen_records"] + freeze["without_documented_structured_screen"] == 143
    baseline = read(POP / "BASELINE-RECONCILIATION-v0.6.csv")
    assert len(baseline) == 112
    assert sum(r["current_disposition"] == "PENDING_EXACT_VERSION" for r in baseline) == 50
    assert sum(r["current_disposition"] == "RECOVERED_V02" for r in baseline) == 2
    assert freeze["unique_partnerships"] is None and freeze["final_national_population"] is None
    assert freeze["execution_state"] == "PAUSED_WITH_OPEN_ISSUES"
    assert not freeze["programme_complete"] and not freeze["background_execution"]
    assert freeze["governance"]["G2B"] == "HOLD"
    assert freeze["pop_analytics"]["new_fully_accepted_profiles"] == 0
    assert all(r["checkpoint_state"].startswith("PAUSED") for r in read(POP / "WORK-REGISTER.csv"))
