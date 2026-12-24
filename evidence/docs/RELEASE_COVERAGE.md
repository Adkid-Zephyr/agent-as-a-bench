# Release contents and execution requirements

The release provides code and records for recomputing the paper's measurements and inspecting its test generators and examples.

| Material | Included |
| --- | --- |
| Scores and uncertainty | Numerical exports, arithmetic and bootstrap calculations, plotting code |
| Test construction | 486 build directories, generated samplers, frozen input sequences, application records and available final checks |
| Generation prompts | 3,087 initial and revision requests with upstream program bodies represented by ordered hashes |
| Complementation and compression | Development records, fixed-panel statuses, six-target comparison and input-level repetition records |
| Larger-budget comparisons | Method–target matrices, case identities, construction-based selection and specification rules |
| Generator follow-ups | Input labels, target counts and table calculations |
| Rebuttal checks | Four case checks, matched-seed outcomes and sampler source, EvalPlus selection requirements and resulting target outcomes |

## Running the code

`python3 verify.py` recomputes results from these records. It covers the numerical analyses, test-sequence identities and recorded-observation checks listed in [the result map](RESULTS_REPRODUCTION.md).

To rerun the original program executions, the remaining requirements are the upstream target and construction program bodies, the original execution harness and container dependencies. The full upstream corpus and every raw provider or execution receipt are outside this release. Upstream terms are recorded in [third-party notices](../THIRD_PARTY_NOTICES.md).

The [methods guide](METHODS.md) explains the populations, specification-based labels and unresolved outcomes used by the calculations.
