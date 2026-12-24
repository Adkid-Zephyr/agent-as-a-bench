# Rebuttal evidence

`case_audit.json` contains fresh outputs for four selected cases, with specifications and source identities. `matched_seed.json` records each of the original eight positions; build 0 has an entry-only diagnostic separate from the raw interface. Build 1 invalid arrays were reproduced exactly, as recorded in `invalid_slot_identity.json`. `samplers/` contains the archived generated sampler code; verification treats it as data and never executes it.

`reducer_selection.json` contains coverage, mutant-kill and construction-sample requirement maps and selected IDs, frozen before the separate target evaluation in `reducer_results.json`. The latter retains every selected-input output in this new reducer comparison, as well as mismatch witnesses and summaries. `upstream_minimization.py` is the pinned EvalPlus source under its upstream Apache-2.0 terms; `upstream.json` records provenance. Verification extracts only its pure greedy-cover function and recomputes selections.

The verifier recomputes the reported comparisons from the recorded outputs. The combined EvalPlus procedure was evaluated on the four original tasks with the fixed construction pool. Source execution requires the upstream target corpus and an isolated environment.

The final comparator audit aligned exact equality with upstream EvalPlus. Rechecking the requirement matrices and selected sets left them unchanged; `oracle_alignment.json` records that correction.
