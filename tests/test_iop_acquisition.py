"""IOP acquisition helper: offline integrity and safety checks; no network."""
import importlib.util
import hashlib
from pathlib import Path
import pytest

P = Path(__file__).resolve().parents[1] / "research/partnerskap-iop/corpus/acquire_originals.py"
spec = importlib.util.spec_from_file_location("iop_acquire", P)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def test_allowlist_and_private_target(tmp_path):
    assert mod.validate_url("https://media.helsingborg.se/example.pdf")
    for url in ("http://media.helsingborg.se/example.pdf", "https://example.org/a.pdf",
                "https://user@media.helsingborg.se/a.pdf"):
        with pytest.raises(ValueError):
            mod.validate_url(url)
    with pytest.raises(ValueError):
        mod.safe_target(mod.ROOT / "originals")
    assert mod.safe_target(tmp_path) == tmp_path.resolve()

def test_offline_acquisition_hashes_and_never_approves(tmp_path, monkeypatch):
    payload = b"%PDF-1.4\nsynthetic test payload"
    url = "https://media.helsingborg.se/example.pdf"
    class Response:
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def geturl(self): return url
        def read(self, n): return payload
    class Opener:
        def open(self, request, timeout): return Response()
    monkeypatch.setattr(mod, "build_opener", lambda *args: Opener())
    monkeypatch.setattr(mod, "rows", lambda path: (
        [{"candidate_id":"IOP-TEST", "document_source_id":"source-test"}] if path == mod.INDEX else
        [{"source_id":"source-test", "access":"public", "original_url":url}]))
    result = mod.acquire(["IOP-TEST"], tmp_path)
    assert result[0]["status"] == "ACQUIRED_NOT_REVIEWED"
    assert result[0]["sha256"] == hashlib.sha256(payload).hexdigest()
    assert result[0]["harp"] == result[0]["rights"] == "PENDING"
    assert (tmp_path / result[0]["filename"]).read_bytes() == payload
