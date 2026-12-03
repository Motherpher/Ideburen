# WP execution and closure protocol
Director instruction 2026-12-03. Applies to IOP WP00–06.

| Status | Meaning |
|---|---|
| EJ PÅBÖRJAD / NOT_STARTED | Not initiated |
| ÖPPNAD / OPENED | Only while actually executing |
| FÄRDIG / COMPLETED | All acceptance criteria passed |
| FÄRDIG MED ISSUES / COMPLETED_WITH_ISSUES | Feasible work executed; unmet criteria individually transferred to gate-issue register |
| LÖST OCH FÄRDIG / RESOLVED_AND_COMPLETE | Recorded issues resolved and verified |

Never leave a finished execution turn as ACTIVE, PARTIAL or PREPARED. Open execution is transient. For every issue record exact affected scope, evidence, impact, resolution criteria and dependent gate. Closing execution with issues does not certify unmet criteria or waive gates. Subsequent WP may execute independently feasible work; dependency gates apply only to affected work. Preserve evidence and historical checkpoints. No automatic publication or G1 approval.