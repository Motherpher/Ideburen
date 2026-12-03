# Proposed IOP Corpus data contract

This proposed contract implements the design of [IOP-AF 1.0](../framework/IOP-AF-v1.0.md); WP01 checkpoint 01 has established a discovery-only candidate index and canonical source metadata links; no production corpus or schema migration has been performed. Source authority stays in [manifests/source_registry_v1.csv](../../../manifests/source_registry_v1.csv), with existing source_v1 schema, HARP and rights status. Store source IDs as foreign keys. Do not add a competing source registry.

Grain: U1 IOP partnership; U2 agreement version; U3 document/appendix (canonical source ID); U4 section; U5 meaning-bearing passage; U6 coding assertion; U7 relation. Separate versions from unique partnerships and avoid counting repeated references as separate agreements. Many-to-many relationships require join records.

Source classes S1 signed agreement; S2 officially issued/decided version with verified status; S3 proposal; S4 appendix/work plan; S5 decision memo; S6 guideline; S7 evaluation; S8 registry/press/presentation; S9 research/national guidance/legal source. S1/S2 primary agreement evidence; S3 separate; S4 context/contractual status separately recorded; S5–S9 do not prove exact agreement wording.

Proposed logical registers: M01 IOP master; M02 source linkage (not independent authority); M03 text corpus; M04 concept lexicon; M05 needs; M06 operations; M07 actors; M08 roles; M09 commitments; M10 institutions; M11 relations; M12 comparative profiles; M13 analytical memos; M14 audit log. Version IDs and source IDs must be explicitly linked.

Coding record fields: IOP-ID, VERSION-ID, DOC-ID/source_id, SECTION-ID, TEXT-ID, page/paragraph locator, original passage, original term, normalized term, domain/code, actor, normative function, abstraction, related codes, interpretation, evidence status, alternatives, reviewer status, codebook version. Relation records identify subject, predicate, object, source passage and evidence status. No unverified data is zero.

Original files, private storage IDs, unapproved extracts and raw staging remain outside public Git. Publication of any verbatim clause or derivative requires rights/privacy review and authorization. Source links are discovery until checked; verify source authenticity, extraction accuracy, comparability and redistribution separately. Link access dates and Harvard references after verification. See [checkpoint 01](WP01-CHECKPOINT-01.md) for registered candidate sources. Candidate IDs are not validated IOP/version IDs.

Source review route: direct publisher reading preferred; no mandatory local original/hash when reliable full text, identity, version and locators can be verified. Preserve checksum_status=not_computed where applicable, plus review route, access date, scope, limitations and review outcome. See [source review protocol](ORIGINALS-PROTOCOL.md).

WP01 closure: [candidate index 0.3](candidate-index-v0.3.csv), [source review](source-review-wp01.csv), [version relations](version-relations-wp01.csv), [pilot manifest](../pilot/PILOT-MANIFEST-v0.2.csv). Admitted S2 means authoritative published agreement wording for internal text analysis, not independent proof of execution. Candidate IDs remain distinct from version and partnership IDs.
