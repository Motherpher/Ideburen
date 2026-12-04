# IOP gate issues — 2026-12-03
WP01 is closed with issues, not accepted as a completely validated national corpus. Gate issues are separate from WP execution status. All below OPEN unless stated. Owner: IOP research lead (human review/publication decision remains Director).

| ID | Issue | Gate / resolution |
|---|---|---|
| GI-01 | Source unavailable, failed extraction, or unreadable body | Exclude affected originals from analysis; obtain readable authoritative text or permitted visual review and verify. No mandatory download. |
| GI-02 | Missing material annexes or figure | Exclude complete-package coding for affected cases; locate and review attached work/activity/participation documents or material embedded figure; verify relation. |
| GI-03 | Register or decision lead only | Context/discovery only; locate actual agreement, appendix and published/decided status before admission. |
| GI-04 | Proposal/decision dossiers — complete approved agreement review outstanding | 13 Uppsala proposal dossiers, Göteborg proposal and Linköping conditional decision protocol source-type checked; exact final agreement status and full text not validated. Verify decision and applicable approved text; do not treat as access failure. |
| GI-05 | Legacy inventory identity and coverage | 133 reconstructed labels/slots dispositioned, but exact old source export and version identity not verified; reconcile originals, remaining geographies and context references. |
| GI-06 | Independent review, execution status and release rights | Internal S2 text-only admission is not S1 execution proof or full RefA. WP02 may code public text as text; unresolved passages/status explicitly marked. Internal source-based acceptance at G1; full source-specific RefA, rights, privacy and approval before G2. |
| GI-07 | Unresolved version/partnership relations and dates | Do not merge ambiguous families; compare authoritative originals/decisions, resolve RF-SISU and Red Cross dates, Barnombudet municipal vs regional status. |
| GI-08 | Sample coverage | Pilot covers 3 authorities with concentration in Helsingborg. No national representativeness. Broaden verified corpus for WP04 and stratify/report coverage; state and additional geography not established. |

## Affected candidate IDs
- GI-01: IOP-C-SK-001; IOP-C-SK-002; IOP-C-SK-003; IOP-C-SK-004; IOP-C-SK-005; IOP-C-SK-006; IOP-C-SK-007; IOP-C-SK-008; IOP-C-SK-009; IOP-C-SK-010; IOP-C-SK-011; IOP-C-SK-012; IOP-C-SK-013; IOP-C-SK-014; IOP-C-HB-009; IOP-C-HB-013; IOP-C-HB-015; IOP-C-TR-001; IOP-C-TR-003; IOP-C-VG-003; IOP-C-VG-005; IOP-C-VG-006; IOP-C-VG-007; IOP-C-VG-008; IOP-C-VG-009; IOP-C-VG-010; IOP-C-VG-011; IOP-C-VG-012; IOP-C-VG-013; IOP-C-VG-014; IOP-C-VG-015; IOP-C-VG-018; IOP-C-VG-019; IOP-C-UK-014
- GI-02: IOP-C-HB-001; IOP-C-HB-005; IOP-C-HB-014; IOP-C-VG-001; IOP-C-VG-020
- GI-03: IOP-C-UM-001; IOP-C-UM-002; IOP-C-UM-003; IOP-C-UM-004; IOP-C-UM-005; IOP-C-UM-006; IOP-C-UM-007; IOP-C-UM-008; IOP-C-UM-009; IOP-C-LU-001; IOP-C-LU-002; IOP-C-LU-003; IOP-C-LU-004; IOP-C-ST-001; IOP-C-ST-002; IOP-C-ST-003; IOP-C-ST-004; IOP-C-JK-001; IOP-C-JK-002; IOP-C-KA-001; IOP-C-KA-002; IOP-C-KA-003; IOP-C-KA-004; IOP-C-KA-005; IOP-C-KA-006; IOP-C-KA-007; IOP-C-KA-008; IOP-C-KA-009; IOP-C-KA-010; IOP-C-KA-011; IOP-C-KA-012; IOP-C-KA-013; IOP-C-RU-001; IOP-C-GO-002; IOP-C-GO-003; IOP-C-LI-002
- GI-04: IOP-C-UK-001; IOP-C-UK-002; IOP-C-UK-003; IOP-C-UK-004; IOP-C-UK-005; IOP-C-UK-006; IOP-C-UK-007; IOP-C-UK-008; IOP-C-UK-009; IOP-C-UK-010; IOP-C-UK-011; IOP-C-UK-012; IOP-C-UK-013; IOP-C-GO-001; IOP-C-LI-001
- GI-06: IOP-C-HB-002; IOP-C-HB-003; IOP-C-HB-004; IOP-C-HB-006; IOP-C-HB-007; IOP-C-HB-008; IOP-C-HB-010; IOP-C-HB-011; IOP-C-HB-012; IOP-C-HB-016; IOP-C-TR-002; IOP-C-TR-004; IOP-C-VG-002; IOP-C-VG-004; IOP-C-VG-016; IOP-C-VG-017
- GI-05: [legacy reconciliation](corpus/legacy-reconciliation-wp01.csv).
- GI-07: [version relations](corpus/version-relations-wp01.csv) and [historical reconciliation](corpus/RECONCILIATION.md).
- GI-08: [pilot manifest](pilot/PILOT-MANIFEST-v0.2.csv).

GI-01–05/07–08 do not block pilot work on the 14 admitted distinct S2 texts. They block claims dependent on excluded sources or corpus completeness. GI-06 retains G1/G2 HOLD until applicable internal acceptance and approval.
## WP02 gate issues — 2026-12-03
WP02 execution closed with issues. Prior GI-01–08 remain in force; these additions do not waive them.

| ID | Affected scope | Resolution / gate |
|---|---|---|
| GI-09 | WITHDRAWN | External review and blind handoff requirement removed by Director 2026-12-04. No independent review claimed. |
| GI-10 | Evidence units, candidate term labels, exact E1 clause boundaries and visual/OCR-dependent passages | Reopen publisher originals, verify exact passage spans and locators, distinguish E1 quotation from E2/E3 and resolve compound-unit segmentation; full clause library remains gated. No verbatim extracts or unapproved derivatives in public Git. WP03/G1 and full RefA/G2 as applicable. |
| GI-11 | Source-specific date, role/governance, amount and placeholder ambiguities identified in private audit | Resolve via original/official decision or preserve AM/UN with documented reason; no assumed executed status or silently corrected values. Impacts affected coding only; G1/G2 as relevant. |

Private archive contains scope-specific audit and calibration IDs, with a verified checksum in [WP02 closure](pilot/WP02-CLOSURE.md). No private storage locator or analysis data published. WP03 subsequently closed with issues; G1/G2 remain HOLD.

## WP03 disposition — 2026-12-03

| ID | Status | Remaining resolution |
|---|---|---|
| GI-09 | CLOSED — requirement withdrawn | Internal calibration retained; external review no longer required. |
| GI-10 | OPEN — partly mitigated | All publisher documents reopened as text; lexical audit and E2 component distinctions complete. Exact E1 spans and clause/actor attribution, visual/OCR verification and complete clause library remain unverified. |
| GI-11 | OPEN — partly mitigated | Source-specific audit preserves ambiguity and unknowns. Some document identities clarified; unresolved execution/status, dates, roles, governance, amounts and placeholders remain source-specific. Obtain authoritative evidence or retain AM/UN with documented limits. |
| GI-12 | CLOSED — requirement withdrawn | No mandatory timed Core trial. |

Prior GI-01–08 remain in force. [WP03 closure](pilot/WP03-CLOSURE.md), [QA](pilot/WP03-QA-RECEIPT.json), [internal acceptance](pilot/G1-INTERNAL-ACCEPTANCE.md). No simulated review, public empirical release or approval.

2026-12-04: GI-10/11 remain evidence-specific, not external-review dependencies. G1 internal acceptance only. G2 unchanged.

## G1 internal audit disposition — 2026-12-04
- GI-10: OPEN, evidence-specific; 46 targeted units checked, 89 assertions scope-limited, 2 excluded, 478 prior assertions provisional; no exact E1 spans. Use only verified scope; candidates and unresolved attribution excluded from verified claims. Not a blanket method blocker if Director accepts restricted use.
- GI-11: OPEN, evidence-specific; distinguish source wording, ambiguity and actual execution. Preserve AM/PA/UN or exclude unsupported claims. Not a blanket method blocker with restricted use.
- GI-09/12: CLOSED by requirement withdrawal, unchanged. GI-01–08 remain where applicable. G1 recommendation only; G2 unchanged. [Current decision record](pilot/G1-DECISION-RECORD.md).

## G1 decision — 2026-12-04
G1 PASS by Director instruction. GI-10/11 remain evidence-specific, not blanket blockers. GI-06 retains G2 source/status/rights requirements. GI-09/12 withdrawn. No public release authorized.

## WP04 disposition — 2026-12-04
GI-01 partly mitigated: SK-011 read and admitted as S2 text, SK-002 visually read main text (GI-02 annex missing), SK-006/008/013 limited passages only. GI-02/04/07 remain for missing figures/annexes and final agreement/decision status, including Uppsala proposals. GI-08: primary corpus broadened to 4 authorities, no population inference. GI-10/11: 202 new bounded assertions; remaining exact E1 and unreviewed clauses are excluded from verified claims. GI-06 G2 remains. GI-05 unchanged; GI-09/12 remain withdrawn. See [candidate dispositions](core/candidate-disposition-wp04.csv). WP04 FÄRDIG MED ISSUES; G1 PASS; G2 HOLD. No additional universal gate introduced.

## Current R01 disposition — 2026-12-04
The current per-issue register is [issue-disposition-r01.csv](resolution/issue-disposition-r01.csv); earlier issue lists are historical, not current candidate-level dispositions. [Candidate dispositions](resolution/candidate-disposition-r01.csv). R01 FÄRDIG MED ISSUES; G1 PASS, G2 HOLD. GI-09/12 remain withdrawn; all other issues remain scoped to evidence, coverage or G2. No external dependencies introduced.

## WP05 disposition — 2026-12-04
GI-01/02: NSPH primary text recovered for this reading; Nätverket main text visually reviewed, follow-up annex remains absent. GI-03/04/07/08: no promotion of proposal/partial sources; 15 primary families and four authorities unchanged; historical NSPH extension after 2025 not verified. GI-10/11: 269 scoped E2 assertions; no exact E1 spans; brackets in dates/amounts, invalid reporting date and conditional renewal language remain source-specific uncertainty. GI-06: full RefA, legal execution status and publication/rights remain unresolved at G2. GI-09/12 withdrawn. WP05 FÄRDIG MED ISSUES. No new general gate. [Acceptance](extended/WP05-ACCEPTANCE.md).

## WP06 synthesis disposition — 2026-12-04
GI-10 partly reduced: both prior unavailable NSPH terms verified visually and textually on page 6; 45 previous document-token hits retained. 14 checked short excerpts, four visual, ten text-based; not complete E1 clauses. GI-01–08/10–11 remain scoped; 18 non-EX consolidated assertions explicitly retained, 478 earlier provisional pilot assertions not upgraded. GI-06 full RefA/status/rights/privacy/publication still G2. GI-09/12 withdrawn. WP06 FÄRDIG MED ISSUES; no active WP or new general gate. [G2 decision preparation](synthesis/G2-DECISION-PREPARATION.md).

## G2-A decision — 2026-12-04
[G2-A PASS](synthesis/G2-A-APPROVAL.md) for bounded internal organizational application. G2-B HOLD; GI-06 publication requirements and parent release gates unchanged. Other evidence-specific issues retained, GI-09/12 withdrawn. No automatic evidence upgrade or new general gate.

## POP programme scoped issues — 2026-12-04
See [POP issue register](population/OPEN-ISSUES.csv). GI-01/02/03/04/05/07/08 remain evidence-specific; under the Director's population correction partial agreement bodies are eligible, with unavailable fields explicitly marked, and proposals have a separate source class. POP issues are work/coverage issues, not new universal method gates. G2-B remains HOLD.
