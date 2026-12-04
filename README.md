# Ideburen — Sveriges civilsamhälle i data, beslut och geografi

**Status: implementation / pre-release.** National evidence infrastructure for Sweden's 21 counties and 290 municipalities (2000 onward).

## Scope
1. **Organisations**: registered entities, sector, activity, employment and geographic distribution.
2. **Institutions**: LÖK, RÖK, policy, guidelines, councils and partnership structures.
3. **Decision pathways**: initiative → consultation → preparation → decisions → implementation → follow-up.

Evidence is not a completed national census: initial Excel files are **research inventories**, not population data. Blank and unverified are never zero.

## Architecture
Google Drive stores original documents; this repository stores public metadata, scripts, curated tables, audits and versioned exports. QGIS consumes spatially referenced files; [FF-Spatial](https://github.com/Motherpher/FF-Spatial) remains a separate, read-only downstream integration target.

## Quick start
```bash
python -m pip install -e '.[dev]'
python -m ideburen.cli validate
python -m pytest -q
# When authorized local seed spreadsheets are available:
python -m ideburen.wp04 --municipal /secure/national_inventory.xlsx --uppsala /secure/uppsala_registry.xlsx --out build/wp04
python -m ideburen.cli package --input build --out build/ideburen_tables.gpkg
```

See `docs/ARCHITECTURE.md`, `docs/HARP.md`, `docs/QGIS.md` and `docs/RELEASE_STATUS.md`. The GeoPackage is **non-spatial until an authorized boundary dataset is supplied**; do not present it as a choropleth layer.

**Authority:** Director; Pius System Codex 5.0 Appendix O/HARP. No autonomous inference of missing evidence. No private data, tokens, unlicensed PDFs or organizational contact persons in this public repository.

## Source & publication registry (WP03)
`manifests/source_registry_v1.csv` maintains stable source IDs, Harvard-style references, provenance, HARP/rights and checksum states. `data/curated/publications/publication_registry_v1.csv` records publication editions; `study_family_registry_v1.csv` prevents duplicate counting of the same study. Validate using `python -m ideburen.sources validate`. Original documents and private Drive file identifiers are not published. See [WP03 documentation](docs/WP03_SOURCE_REGISTRY.md) and [acceptance](docs/WP03_ACCEPTANCE.md).

## WP04 – reproducible spreadsheet ingest
The canonical two-workbook inventory ingest is `python -m ideburen.wp04`; the earlier `ideburen.cli ingest` remains a legacy compatibility path and does **not** preserve all nine sheets. WP04 records all source rows locally, separates municipal profiles, supplements, historical association membership and decision-chain stages, and blocks false zero values or unknown municipality joins. All generated staging must remain private; **no original XLSX or raw row exports belong in Git**. See [WP04 acceptance](docs/WP04_ACCEPTANCE.md).

## Decision Engine — WP05
Source-traceable, non-causal institutional decision graphs are implemented in src/ideburen/decision_engine.py. Uppsala and Tierp pilots and review gaps: [WP05 pilots](docs/WP05_PILOTS.md). The canonical engine reads private WP04 outputs locally and produces GraphML/CSV cases, actors, document locators, chronological edges, uncertainty and review requests. [Specification](docs/WP05_DECISION_ENGINE.md) and [acceptance](docs/WP05_ACCEPTANCE.md). Original municipal decisions still require source-by-source HARP RefA audit; no legal-decision publication is authorized.

## WP06 Statistical Pipeline
Verified national summary reference points (SCB 2023/2024) are kept separate from the Uppsala 2022 seven-legal-form municipality series. `python -m ideburen.statistics validate` checks definitions and provenance; `python -m ideburen.statistics build --out build` writes QGIS-joinable, non-spatial tables with missingness and comparability gates. See [WP06 specification](docs/WP06_STATISTICS.md) and [acceptance](docs/WP06_ACCEPTANCE.md). The published WP04 inventory is not a complete national statistical register.

## WP07 QGIS integration
`python -m ideburen.gis validate-attributes --gpkg build/ideburen_tables.gpkg --source-dir build` verifies the *non-spatial* GeoPackage and WP06 input checksums. `python -m ideburen.gis prepare --gpkg build/ideburen_tables.gpkg --source-dir build --out build/gis_handoff.json` creates a ready-for-QGIS attribute handoff receipt. Licensed, authentic **2022** municipal boundaries, provenances, geographic topology and human review are still needed for an actual 2022 map. The guarded `.qgz` builder is in `geo/qgis/build_project.py`. See [WP07 guide](docs/WP07_QGIS_INTEGRATION.md) and [acceptance](docs/WP07_ACCEPTANCE.md).

## WP08 FF-Spatial adapter
The read-only producer adapter exports FF-Spatial-normalized observation fields and provenance from verified WP07 **attribute-only** products. Run `python -m ideburen.ffspatial_adapter --help`. See [contract](docs/FF_SPATIAL_ADAPTER.md) and [WP08 acceptance](docs/WP08_ACCEPTANCE.md). No FF-Spatial bridge job or real QGIS map is created.

## WP09 Quality and Governance
`python -m ideburen.governance audit --source-dir build --out build/wp09` generates a source-level HARP matrix and RAG QA report, passing only if technical integrity gates pass. `python -m ideburen.governance release-check --source-dir build --out build/wp09-release` **fails closed** while evidence, licensing, polygon/QGIS or Director approval gates are red. GitHub Actions publishes QA summaries only, **not** raw statistical files, original workbooks or maps. See [QA method](docs/WP09_GOVERNANCE.md), [RAG register](docs/WP09_RAG_REGISTER.md), and [acceptance](docs/WP09_ACCEPTANCE.md).

## WP10 internal pilot candidate (not a public release)
The reproducible v0.1.0-rc1 internal freeze validates Uppsala eight municipal 2022 observations and nine Sörmland 2023 municipal annex *metadata* entries, preserving blank/not-extracted figures. The frozen manifest pins exact Git revision and SHA-256 of inputs/outputs. GitHub Actions verifies the freeze but does not upload WP10 data, create a public tag, or authorize maps. See [WP10 method](docs/WP10_PILOT_RELEASE.md), [acceptance](docs/WP10_ACCEPTANCE.md), and [changelog](docs/WP10_CHANGELOG.md).

## SCB API Ledger (separate from WP10 public release)
A versioned API/source registry and a policy separating juridical form from SNI now exist under `config/api_ledger/`. Execute `python -m ideburen.api_ledger validate` or `python -m ideburen.api_ledger plan --out build/api_ledger/plan.json`. This is a **dry-run only**; SCB personal API-key access, the machine-readable v2 OpenAPI contract and any live row downloads are not configured. No secrets or raw register records are committed. See [API ledger](docs/API_LEDGER.md).

## Partnerskap IOP — independent research work area
[Partnerskap IOP](research/partnerskap-iop/README.md) studies Swedish idéburna offentliga partnerskap across sectors, actors and levels of government: needs, operating areas, activities, roles, mandates and institutional arrangements. [IOP-AF 1.0](research/partnerskap-iop/framework/IOP-AF-v1.0.md) is the approved design baseline. **G0 PASS; IOP-WP01–03 FÄRDIG MED ISSUES; G1 PASS for internal analysis, with evidence-use restrictions.** Internal Core production coding authorized; no research publication authorized. Uses existing source registry and HARP/rights gates; no parallel source authority.

### IOP Core analysis
Director G1 PASS (internal method). IOP-WP04 FÄRDIG MED ISSUES; [closure](research/partnerskap-iop/core/WP04-CLOSURE.md) and [QA receipt](research/partnerskap-iop/core/WP04-QA-RECEIPT.json). No publication approval; G2 and parent release gates remain HOLD.

### IOP-R01
[Consolidated resolution](research/partnerskap-iop/resolution/R01-CLOSURE.md) closed with issues; G1 PASS, G2 HOLD. No parent release-gate change.

### IOP-WP05
[Extended institutional analysis](research/partnerskap-iop/extended/WP05-CLOSURE.md) closed with issues; G1 PASS, G2 HOLD. No parent release-gate change.

### IOP-WP06
[Internal synthesis and knowledge products P01–P09](research/partnerskap-iop/synthesis/PRODUCT-REGISTER.md) delivered; [closure](research/partnerskap-iop/synthesis/WP06-CLOSURE.md). G1 PASS, G2 HOLD; no parent release-gate change.

### IOP current application decision
[G2-A PASS](research/partnerskap-iop/synthesis/G2-A-APPROVAL.md): bounded internal organizational application of P01–P09 authorized. G2-B HOLD, parent release gates unchanged. Historical WP00–06 and R01 closed; national POP01–09 programme unfinished. WP05 and WP06 CI passed.

### National IOP total investigation — POP01–09
[Population programme](research/partnerskap-iop/population/README.md) is the current operational entry point. All identified readable versions are eligible for D1–D8 and K01–K15; no strategic subsample. [Population freeze v1.0](research/partnerskap-iop/population/FREEZE-v1.0.md) records 143 readable working records, 142 distinct canonical source IDs and paused acquisition at checkpoint v0.6. [Updated report 2.0 — status](research/partnerskap-iop/reports/README.md). Historical checkpoints remain traceable; full-population analysis is incomplete.

## IOP — current report and population freeze (2026-12-04)
[Report 2.0](research/partnerskap-iop/reports/README.md) · [Frozen population](research/partnerskap-iop/population/FREEZE-v1.0.md) · [143-record index](research/partnerskap-iop/population/READABLE-REGISTER-v0.6.csv). Director paused acquisition at v0.6. 78 records have documented scoped analysis/screening; 65 lack a structured screen. No completed national census, new accepted full profiles or public empirical release. G2-B HOLD.
