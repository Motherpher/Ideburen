# IOP-WP01 — checkpoint 02
2026-12-03. Continued execution authorized. **PARTIAL / access-blocked**.

## Result
- 11 previously unresolved VGR document locators resolved directly from the official index: 4 PDFs with text, 1 PDF without usable text, 6 direct requests failed. No new partnership rows; 106 candidates retained. 11 canonical source entries added (no competing registry).
- 19 candidate PDFs plus the Kraftens hus annex reopened; screenshots attempted on all 20, all failed in web viewer. Direct network and download-tool attempts for REKO also failed. Alternative text fetch returned REKO sections through signature block, but no original binary or page image. Text extraction is not evidence of executed signatures.
- REKO term confirmed in section 8; Vorta Drom section 1 references an appendix not in the retrieved three-page PDF. VGR Brottsofferjour p.2 distinguishes signing organization from cooperating organizations. VGR Rosengrenska docket in OCR differs from URL; manual review needed.
- 15 heterogeneous candidates shortlisted for WP02 preparation only, no pilot admission or empirical coding. Three authorities represented; source access bias remains substantial. No central-government or small-municipality agreement available in the shortlisted set. Do not treat selection as a representative sample.

## Current access categories
- pdf_no_text: 22
- link_blocked: 12
- pdf_text_available: 22
- page_opened: 11
- registry_only: 33
- search_metadata: 6

## Original acquisition and validation
[Retrieval protocol](ORIGINALS-PROTOCOL.md) and [acquisition script](acquire_originals.py) establish a local-only, bounded workflow. Run on a network-enabled authorized workstation; use a private path outside Git. Actual binaries and hashes are still absent. The script does not infer executed status, license, validity or HARP approval. No private raw material committed. 

## Remaining gates
Previous 110 discovery rows remain individually unreconciled. Original archive and independent manual review are outstanding. G1/G2 HOLD; WP02 remains blocked for empirical coding. Do not label the framework validated or source data published. Future execution must use the current candidate index, not the historical snapshot.

Sources: [VGR index](https://www.vgregion.se/halsa-och-vard/vardgivarwebben/avtal-och-samverkan/iop---ideburet-offentligt-partnerskap/aktuella-ioper/), [Helsingborg index](https://oppnasoc.helsingborg.se/organisation/dokument-och-rapporter/samverkan/), [Trelleborg index](https://www.trelleborg.se/uppleva-gora/foreningar/ideburet-offentligt-partnerskap-iop/), [Region Skåne index](https://utveckling.skane.se/regional-utveckling/samarbeten-och-projekt/samarbeten/samverkan-med-ideburen-sektor/ideburet-offentligt-partnerskap/). Accessed 2026-12-03. Exact document locators in canonical source registry. HARP ITR2/5/6 pending.

## Engineering correction
CI run 47125405339 passed source integrity but failed governance because the secret scanner mistook a Swedish public document URL slug for an OpenAI key. A narrow token-prefix boundary correction and regression tests preserve detection of standalone keys and keys in URL query parameters. Added offline tests for the original acquisition helper and checked redirects against the publisher allowlist before following. No governance or release gate disabled. CI must be checked on the repair revision; real network acquisition remains outstanding.
