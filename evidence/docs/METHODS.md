# Evaluating added and retained detections

## Applying the measurements

1. Fix the task specifications, reference comparison rules, program panel and full test suite. Record which programs were available during test generation.
2. Freeze the generated tests and their input order before applying them to the evaluation programs. Count invalid and repeated inputs against the stated budget.
3. For complementation, check whether a generated test exposes a specification-supported error in a program that passes the full suite. Keep the planned program panel as the denominator.
4. For compression, consider programs that pass the original tests and fail the expanded suite. Measure the fraction detected within the smaller budget. Report both the mean within each task, averaged across tasks, and the fraction over all eligible programs.
5. Inspect the inputs behind the differences. Report unresolved cases and retain the same resolution of shared unknowns when comparing methods.

The two measurements answer different deployment questions. A new generator can use both, with the same comparison suite and program panel. The study's data provide examples for adapting the calculations. After inspecting these programs and their errors, a prospective evaluation needs a fresh panel.

## Calculation examples

`studies/prospective/replay.py` implements `target_bounds(bplus, methods, selector)`. It enumerates unresolved full-suite and method outcomes jointly, then calculates detection, additional detection and paired differences for the study's selection rules. The supplied `compact_statuses.json` shows the input fields.

`studies/repetition/recompute.py` implements `macro(rows, key)` for the equal-task average and `summarize(rows)` for task and program averages across the recorded methods. For an eligible row, `REJECT` contributes one, `PASS` zero, and `UNKNOWN` a range from zero to one. To apply these calculations elsewhere, adapt the method names and program records to the new experiment.

## Test generation in this study

A task is a HumanEval function specification. Construction programs provide feedback during generation. Targets are other implementations used for evaluation. A test input is a JSON list of positional arguments. A test package records the sampler, its frozen input sequence and the reference information needed to evaluate it.

The original generator is recorded as GPT-5.6-Luna with medium reasoning. Procedure C proposes an input sampler, runs eight inputs on construction programs and the reference, receives those outcomes for one revision, and undergoes a final eight-input check. Acceptance requires parseable code and at least one executable input. Failed builds use the recorded mutation fallback. Each task has three builds sharing the construction setting and initial input.

At evaluation, the usual sequence contains that shared input followed by 31 seeded inputs. Invalid, repeated and unresolved inputs consume slots. The records retain historical missing positions and unavailable final checks.

## Comparisons

Selection chooses among three builds using acceptance and the number of construction programs rejected. New@k measures additional output mismatches after the initial input. The later complementation analysis checks the specification before assigning error credit.

Random8 and Greedy8 select eight existing suite inputs. The additional comparison in `rebuttal/` uses EvalPlus's published combined reduction procedure with its resulting input counts. Test selection uses construction programs. CodeLlama target outcomes are evaluated after the selection is fixed.

The development and CodeLlama comparisons have different programs and eligible task sets. Exploratory Grok, Terra and Sol comparisons reuse the fixed 20-task, 120-program panel. Repeated builds are analyzed within tasks.

## Labels and records

Specification-based labels were produced with AI assistance. The recorded outcomes include unresolved executions and cases where references disagree, such as the date-format example. The reported bounds account for these recorded unknowns and depend on the retained specification judgments. Independent adjudication across all labels remains an open validation step.

Construction prompts preserve instructions, task information and feedback. Where prompts contained upstream program bodies, the release supplies their ordered SHA256 identities. Generated samplers and concrete input sequences are included as experimental records. [Data definitions](DATA_CARD.md) and [release coverage](RELEASE_COVERAGE.md) describe the files and execution requirements.
