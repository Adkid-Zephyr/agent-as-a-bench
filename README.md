# Agent as a Bench

[**What Do AI-Generated Tests Contribute to Evaluation?**](https://arxiv.org/abs/2612.41635) · [arXiv PDF](https://arxiv.org/pdf/2612.41635) · [OpenReview](https://openreview.net/forum?id=PbGc4khrjc) · [OpenReview PDF](https://openreview.net/pdf?id=PbGc4khrjc) · [Supplement](https://openreview.net/attachment?id=PbGc4khrjc&name=supplementary_material) · [Methods](evidence/docs/METHODS.md) · [Result map](evidence/docs/RESULTS_REPRODUCTION.md)

Fengshuo Liu, Zeyuan Wang, Jing Wang, Lie Luo, Ying Liu, Ruize Sun, Zhenghan Song, Yanran Li

Can a test written with feedback from one program catch a bug in another solution to the same task? We freeze generated inputs before evaluating other programs and ask two questions.

* **What did the full suite miss?** We confirmed one HumanEval omission and no further cases on a separate panel of 120 programs selected in advance.
* **What survives an eight-input budget?** On six failing HumanEval programs, generated inputs detected five failures, random selection detected three and greedy selection detected four. The advantage came from one date task. Both subsets did better on the development programs.

## Check the results

Use Python 3.10 or later. The verification command checks the file manifest, then recomputes results from saved observations using the standard library. It makes no model calls and runs no candidate programs.

```sh
git clone --depth 1 https://github.com/Adkid-Zephyr/agent-as-a-bench.git
cd agent-as-a-bench/evidence
python3 -B verify.py
```

| Audit question | Where to look |
| --- | --- |
| Which programs passed the full suite? | [Fixed panel](evidence/studies/prospective/compact_statuses.json) and [calculation](evidence/studies/prospective/replay.py) |
| Which failures were retained? | [Per-program observations](evidence/studies/repetition/EVALUATION_TABLE.json) and [calculation](evidence/studies/repetition/recompute.py) |
| What explains the HumanEval examples? | [Date and longest-string cases, selection baselines](evidence/rebuttal/README.md) |
| How did the protocol transfer to competition problems? | [USACO cohorts, frozen inputs and verification scripts](evidence/studies/usaco/README.md) |
| Where are the MBPP+ observations and CodeT counts? | [MBPP+ programs](data/mbpp_programs.csv) · [CodeT counts](data/external_input_availability.csv) · [All eight supplementary tables](data/README.md) |

For a focused check, run `python3 -B verify.py --group rebuttal` or `python3 -B verify.py --group usaco` from the same directory. Numerical replay preserves unresolved observations. Assessing whether an input is valid under a task specification still requires reading the task. See [coverage and exclusions](evidence/docs/RELEASE_COVERAGE.md), [AI use](evidence/docs/AI_USE.md) and [figure instructions](evidence/README.md).

## Version and attribution

The [OpenReview record](https://openreview.net/forum?id=PbGc4khrjc) dates the submission to 16 September 2026 and the revision to 19 November 2026. Cite [arXiv:2612.41635](https://arxiv.org/abs/2612.41635) and include the repository commit when referring to an experiment.

The `evidence/` directory preserves all 7,045 files of the [review mirror](https://anonymous.4open.science/r/agent-as-a-bench-1C88/) as checked on 24 December 2026, including the historical anonymous citation files. Its Git tree ID is `d4436ea1fc842c110f475c53accdda1455f7e352`. Verify it from the repository root with `git rev-parse HEAD:evidence`. The [manifest](evidence/MANIFEST.json) lists the other 7,044 files and their SHA-256 checksums.

Author-controlled code is available under [Apache-2.0](evidence/LICENSE). Author-controlled observations and documentation are available under [CC BY 4.0](evidence/LICENSES/CC-BY-4.0.txt). See the [notice](evidence/NOTICE) and [third-party terms](evidence/THIRD_PARTY_NOTICES.md).

To report a discrepancy, open an issue with the commit, task ID, command, observed result and expected result. Omit credentials and private data.
