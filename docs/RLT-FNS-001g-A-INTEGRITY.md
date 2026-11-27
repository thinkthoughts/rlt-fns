# RLT-FNS-001g-A — End-to-end integrity probes

Ten negative probes and two positive controls, pending VPS execution. The probe harness operates on disposable source copies, shares the existing Lake cache and never builds altered source modules. It invokes actual gate scripts and Lean elaboration where applicable; checks specific rejection diagnostics, not just nonzero exit. Original registered files checked unchanged after probes. The sorry probe checks strict compilation rejection, not a standalone custom axiom bypass. Existing parser tests separately cover forbidden axiom reports.

The statement gate now checks the exact Lake library/default-target inventory and scans Verify.lean for additional non-internal declarations while allowing its expected axiom-report lines. The axiom gate rejects stderr. The twenty theorem sources, definition and registered pins remain unchanged.

Limitations: shared cache is trusted, tests do not simulate a malicious verifier or simultaneous alteration of source and trust anchors; internal Lean declarations excluded; no independent kernel replay or authenticated release approval. Python 3.11+ required for tomllib. No mathematical changes, no merge. Run normal verification before the probe harness. Taylor and Vogel certification are separate increments.
