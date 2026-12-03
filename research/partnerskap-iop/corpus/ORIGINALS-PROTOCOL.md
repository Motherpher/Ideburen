# Original-document acquisition and review protocol
This procedure is separate from semantic coding. Execute on an authorized network-enabled workstation from repository root. Originals must not enter public Git. Example:
```bash
python research/partnerskap-iop/corpus/acquire_originals.py --out /secure/iop-originals --candidate IOP-C-HB-016 --candidate IOP-C-VG-001
```
The script accepts reviewed HTTPS publisher locators, limits files to 50 MiB, checks PDF magic, records SHA-256 and creates a private receipt. It cannot certify provenance beyond retrieval, signatures, completeness, reuse rights or HARP. Review all pages visually, compare PDF text with original, check attached annexes and cross-reference official decision, dates and parties. Missing annexes are blocking if relevant. Record page locators, author/date, Harvard citation, identity/version and actual archival checksum. Reviewer completes ITR2, ITR5, ITR6 and records reuse and privacy status separately. Do not upload contact details, unapproved extracts, private file identifiers, or original bytes. Final pilot admission is manual and requires documented review.
The script is a proposed operational helper; network execution has not been tested in the current environment. No claim of acquisition from its mere existence.
