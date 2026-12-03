"""Acquire public IOP PDF originals into a private directory outside the repository.
Never marks a source verified. Run explicitly on a network-enabled authorized host.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT = Path(__file__).resolve().parents[3]
INDEX = ROOT / "research/partnerskap-iop/corpus/candidate-index-v0.3.csv"
SOURCES = ROOT / "manifests/source_registry_v1.csv"
MAX_BYTES = 50 * 1024 * 1024
HOSTS = {"media.helsingborg.se", "mellanarkiv-offentlig.vgregion.se",
         "utveckling.skane.se", "www.trelleborg.se", "www.uppsala.se",
         "www4.goteborg.se", "www5.goteborg.se", "sammantraden.linkoping.se"}

def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def safe_target(path):
    target = path.expanduser().resolve()
    if target == ROOT or ROOT in target.parents:
        raise ValueError("Originals must remain outside the repository")
    return target

def validate_url(url):
    p = urlparse(url)
    if p.scheme != "https" or p.hostname not in HOSTS or p.username or p.password:
        raise ValueError("URL not on reviewed public publisher allowlist")
    return url

class GuardedRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def acquire(ids, out):
    out = safe_target(out)
    out.mkdir(parents=True, exist_ok=True, mode=0o700)
    candidates = {r["candidate_id"]: r for r in rows(INDEX)}
    sources = {r["source_id"]: r for r in rows(SOURCES)}
    unknown = set(ids) - candidates.keys()
    if unknown:
        raise ValueError("Unknown candidate IDs: " + ", ".join(sorted(unknown)))
    ledger = []
    opener = build_opener(GuardedRedirect())
    for key in dict.fromkeys(ids):
        row = candidates[key]
        source = sources.get(row["document_source_id"], {})
        item = {"candidate_id": key, "source_id": row["document_source_id"],
                "status": "NOT_ACQUIRED", "harp": "PENDING", "rights": "PENDING"}
        try:
            if source.get("access") != "public":
                raise ValueError("No registered public original locator")
            url = validate_url(source.get("original_url", ""))
            with opener.open(Request(url, headers={"User-Agent": "Ideburen-IOP-source-review/1.0"}), timeout=30) as resp:
                final = validate_url(resp.geturl())
                payload = resp.read(MAX_BYTES + 1)
            if len(payload) > MAX_BYTES or not payload.startswith(b"%PDF-"):
                raise ValueError("Response is not a bounded PDF")
            digest = hashlib.sha256(payload).hexdigest()
            filename = out / (key + "-" + digest[:16] + ".pdf")
            if filename.exists():
                if hashlib.sha256(filename.read_bytes()).hexdigest() != digest:
                    raise ValueError("Existing file hash mismatch")
            else:
                with filename.open("xb") as f:
                    f.write(payload)
            item.update(status="ACQUIRED_NOT_REVIEWED", sha256=digest, size_bytes=len(payload),
                        filename=filename.name, final_url=final)
        except Exception as exc:
            item["error"] = type(exc).__name__ + ": " + str(exc)
        ledger.append(item)
    return ledger

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--candidate", required=True, action="append")
    args = parser.parse_args()
    out = safe_target(args.out)
    result = acquire(args.candidate, out)
    # Unique receipt per run; do not overwrite earlier evidence.
    import datetime
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    with (out / ("acquisition-" + stamp + ".json")).open("x", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(json.dumps({"attempted": len(result), "acquired": sum(x["status"] == "ACQUIRED_NOT_REVIEWED" for x in result)}, indent=2))
    return 0 if all(x["status"] == "ACQUIRED_NOT_REVIEWED" for x in result) else 2

if __name__ == "__main__":
    raise SystemExit(main())
