# Agent as a Bench

Code and experimental materials for **Agent as a Bench: What Do AI-Generated Tests Contribute to Evaluation?**

Evaluate reusable tests against an existing suite through two questions.

| Question | Measurement | Implementation and data |
| --- | --- | --- |
| Which additional errors do the tests find? | **Complementation** counts specification-supported detections on programs that pass the full comparison suite. | [Fixed-panel calculation](studies/prospective/replay.py) and [recorded outcomes](studies/prospective/compact_statuses.json) |
| Which existing detections survive a smaller budget? | **Compression** measures retention among programs already rejected by the full suite, with averages across tasks and across programs. | [Retention calculation](studies/repetition/recompute.py) and [program-level records](studies/repetition/EVALUATION_TABLE.json) |

This repository covers the HumanEval experiments and the [2026 USACO contest studies](studies/usaco/README.md). The supplementary ZIP accompanying the revised paper contains the MBPP+ program outcomes in `data/mbpp_programs.csv` and the CodeT slot counts in `data/external_input_availability.csv`.

The paper combines these measurements with frozen test generation, comparisons on other implementations, and analysis of the inputs responsible for each detection. The [methods guide](docs/METHODS.md) explains how to apply the evaluation to another test generator.

## Get started

Python 3.10 or later is recommended. From the repository root, run

```sh
python3 verify.py
```

This checks file identities and recomputes the reported results from the supplied records. It uses the Python standard library and runs without model credentials. To check just the additional rebuttal evidence, run

```sh
python3 verify.py --group rebuttal
```

The [result map](docs/RESULTS_REPRODUCTION.md) links each paper result to its data and command. The release supports analysis of recorded experiments. A new execution campaign also requires the upstream programs and execution environment described in [release coverage](docs/RELEASE_COVERAGE.md).

## What you can reuse

- **The evaluation procedure.** Fix the full-suite comparison and the input budget, then measure added detections and retained detections separately.
- **Test generators and inputs.** [Construction records](studies/construction/records/) contain the 486 builds, generated samplers and frozen sequences. [Prompt records](studies/construction/prompts/) preserve the generation and feedback structure.
- **Analysis code.** Recompute scores and uncertainty ranges, compare task and program averages, and examine how the results change across builds and input budgets.
- **Concrete error cases.** [Rebuttal evidence](rebuttal/README.md) contains the longest-string and date examples, initial/revised sampler comparisons, and the EvalPlus reduction comparison.

The HumanEval studies expose one supported full-suite omission and find no confirmed additional detection on the fixed 120-program panel. In the separate six-program comparison, C8 retains five detections, versus three and four for the two eight-input subsets. On the development programs, C8 retains 9 of 18 and both subsets retain 14. The result map provides the corresponding populations and specification qualifications.

## Regenerate the figures

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-figures.txt
.venv/bin/python reproduce_figures.py --output-dir figure-output
```

On Windows, use `.venv\Scripts\python.exe`. The wrapper reads the supplied records and produces the seven statistical figures as PDF and PNG files.

| Paper figure | Output basename |
| --- | --- |
| Figure 2 | `selection` |
| Figure 3 | `confirmation` |
| Figure 4 | `compression` |
| Figure 5 | `exact_subset_attribution` |
| Figure 6 | `deployment_residual` |
| Figure 7 | `deployment_compression` |
| Figure 8 | `deployment_cost` |

## Citation and license

When using the evaluation procedure, code or recorded data, please cite [the paper](https://openreview.net/forum?id=PbGc4khrjc). Anonymous review-stage citation entries are in [CITATION.bib](CITATION.bib) and [CITATION.cff](CITATION.cff).

Author-controlled code is licensed under Apache-2.0. Author-controlled observations and documentation are licensed under CC BY 4.0. [Third-party notices](THIRD_PARTY_NOTICES.md) identify the upstream terms.

[Data definitions](docs/DATA_CARD.md), [release coverage](docs/RELEASE_COVERAGE.md) and [AI use](docs/AI_USE.md) provide the methodological details.
