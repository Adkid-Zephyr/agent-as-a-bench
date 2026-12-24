# Transfer to the 2026 USACO contests

The study froze reusable inputs before testing C++ solutions from USACO-Judge. The first cohort spans six Silver, Gold and Platinum tasks from the first two contests. The confirmation cohort comprises all five matching numeric-output tasks from the Third Contest. Each task uses four construction submissions. Candidate programs come from a mixed model and human archive.

| Cohort | Held-out programs | Local full-suite passes | Confirmed output errors on these passes | Eligible for eight files | Generated | Greedy | Random |
|---|---:|---:|---|---:|---:|---:|---:|
| First six tasks | 174 | 49 | 1 archived accepted program | 24 | 15 | 21 | 23 |
| Third Contest | 79 | 31 | 2 programs on one task: 1 archived accepted and 1 archived memory-limit exceeded | 15 | 13 | 14 | 14 |

One first-cohort generator returned no valid deployment files. For the third-cohort random comparator one additional result was unresolved. File counts do not equalize the number of internal cases or bytes.

## Verify the recorded outcomes

Run `python3 studies/usaco/verify.py` from the repository root. Python's standard library suffices. Each archive contains frozen input/output files, generated Python samplers, per-file outcomes for every held-out program, control selections, and a standalone recomputation script. This reproduces the reported counts and verifies the saved witness records without model calls. The per-task subdirectories expose the model prompts, samplers, four-program feedback, candidate lists, and acceptance decisions as plain text. See [first-cohort protocol](first/protocol.md), [confirmation protocol](third/protocol.md), [Gold witness](first/adjudicated-1569.json) and [Platinum witness](third/adjudicated.json).

## Execution workflow

The original execution code in `workflow/` is adapted for configurable data paths, Docker context and model endpoint. Run it in a fresh working directory with Python 3, curl, and Docker. Set `USACO_WORK` to an absolute scratch directory and `USACO_COHORT` to `first` or `third`. For new model generation, set `USACO_MODEL_BASE` to an authorized Responses-compatible v1 endpoint serving the exact model identifier and `USACO_MODEL_KEY` to its credential. Model calls incur costs and new generations can differ from the archived samples.

1. Run `python3 workflow/prepare.py` from this study directory to fetch the pinned USACO-Judge statements and submissions. Use Docker's Python 3.12 image with g++ installed (historical local image ID `sha256:dd4fe98ab39f91e936f8e7e7a65a3ce59ecfb11e32f9a125b3132779920ba7f7`).
2. Run `python3 workflow/design.py` to fix the split and request initial generators; `python3 workflow/jobs.py` fetches official USACO files and builds the validator, reference and candidate binaries.
3. Run `python3 workflow/stages.py` to execute eight construction seeds, request one revision, select on eight new seeds, freeze 32 deployment seeds, and choose greedy and random eight-file controls. Invalid inputs consume their slots.
4. Run `python3 workflow/eval.py` to record a global freeze before applying the suites to held-out programs. The resulting matrices under `$USACO_WORK/$USACO_COHORT/<problem>/eval/` use the same schema as the archived matrices. The original archives retain the exact published comparison and timing observations.

The published datasets remain subject to their upstream terms. Task statements, candidate code, and original test archives are retrieved from [USACO-Judge](https://huggingface.co/datasets/horizon-llm/USACO-Judge) and the USACO contest site.
