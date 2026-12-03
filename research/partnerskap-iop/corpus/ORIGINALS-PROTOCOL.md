# Original-source review protocol — direct reading first

2026-12-03. Director instruction: if a source can be read where it is published, it need not be downloaded. This supersedes the mandatory local acquisition requirement in WP01 checkpoints 01–02. IOP-AF 1.0 analytical architecture and HARP remain unchanged.

## Route A — preferred: direct reading
1. Open original publisher's document, not only search results or index. Record canonical source ID, official URL, access date, title, issuer, agreement date/period and stable page/section locators.
2. Read complete relevant document and annexes directly. Establish document identity, parties, version, status and completeness. Check for missing pages, garbled text, tables or absent annexes. A complete reliable text layer can suffice for textual analysis; visual verification is required only where material features cannot be verified in text (e.g. scanned text, ambiguous tables or actual signatures). Do not claim a signed document solely from signature lines.
3. Record ITR1, ITR2, ITR4, ITR5, ITR6 evidence separately. Verify agreement status from official decision/publisher evidence if signatures cannot be read; distinguish S1 signed from S2 officially issued/decided. Missing material evidence remains pending. Record access route, reader, date, pages/sections reviewed, exact version, limitations and decision. Independent double coding and rights/privacy requirements remain.
4. No mandatory binary acquisition or SHA-256 for direct reading. Keep checksum status truthfully not_computed, with route and reason in review record. If content changes or link fails, reverify; do not silently substitute versions.

## Route B — exception: private acquisition
Only if direct reading is insufficient, the source is unstable or a separate archiving requirement applies. Existing helper may be used on an authorized workstation:
```bash
python research/partnerskap-iop/corpus/acquire_originals.py --out /secure/iop-originals --candidate IOP-C-HB-016
```
Originals remain outside public Git. SHA-256 records bytes, not source authenticity, signatures, HARP or reuse rights. No public raw files, contact details, unapproved extracts or private identifiers. Network execution of the helper remains unverified.

## Gate
Direct reading replaces mandatory downloading, not source review. Accept an original for pilot only after documented identity/version/status, complete relevant reading, reliable page/section references and HARP validation appropriate to internal analysis. Publication requires full RefA, rights/privacy and Director authorization. Unreadable sources and material gaps remain excluded or pending. Parent Ideburen release policy unchanged.
