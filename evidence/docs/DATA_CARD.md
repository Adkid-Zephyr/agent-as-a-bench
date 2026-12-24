# Data card

## Units and populations

| Study | Programs / tasks | Relevant support |
| --- | --- | --- |
| Original selection | 2,584 / 162 | Three builds per task; retrospective mismatch endpoint |
| Development complementation | 81 / 36 | Mismatch-selected; 18 complete-suite survivors |
| Prospective complementation | 120 / 20 | Six unused implementations per known task |
| Development compression | 87 / 24 | 18 suite rejections on seven tasks |
| CodeLlama compression | 39 / 21 | Six suite rejections on four tasks |
| Repetition archive | 66 / 21 nonempty tasks | Includes 39 previously exposed and 27 further original-test passes |

Some programs occur in multiple studies. Each analysis uses its stated population.

## Core fields

- `task_id`: HumanEval task identifier.
- `artifact_id`: archived producer/task/sample identity.
- `repeat`: zero-based construction build index.
- `args`: ordered positional test arguments.
- `expected`: output under the frozen reference/comparator policy.
- `policy_status` / `policy_methods`: complete-suite-policy comparison.
- `supported_status` / `methods`: separately adjudicated specification-supported comparison where the study defines it.
- `PASS`, `REJECT`, `UNKNOWN`: recorded outcomes on the tests executed.
- `receipt_id`, hashes, and operation identifiers: links among the recorded inputs, executions and outputs.

The 32-input depth archive deduplicates repeated cases by a digest of task, arguments, and reference value. Ordered `case_ids` retain duplicates and occurrence order. The verifier checks case hashes and all 660 method–target references.

## Release transformations

The manifest gives SHA-256 checksums of the distributed files. Raw observation labels and uncertainty outcomes are retained. The largest JSON tables are distributed as gzip files; their decompressed checksums are listed in `provenance/COMPRESSED_INPUTS.json`.

## Intended use

Use the records to study test reuse, suite overlap, build selection and retention under smaller input budgets. Comparisons on this published panel use previously observed programs.

A prospective comparison of a new method requires a separately frozen panel of programs.

Labels beginning with `source-id:` link observations to distinct source records. The associated hashes identify the original observations. Paths beginning with `studies/` or `analysis/` are relative to this repository.
