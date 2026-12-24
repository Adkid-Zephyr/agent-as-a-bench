# Supplementary observations

These eight CSV files come from the authors’ 19 November 2026 [supplement](https://openreview.net/attachment?id=PbGc4khrjc&name=supplementary_material). Table and appendix numbers follow that revision. The descriptions below come from its file guide.

| File | Rows | Description |
| --- | ---: | --- |
| [decimal_inputs.csv](decimal_inputs.csv) | 224 | Table 17. One row per generated input and eligible program on MBPP+ task 759. Preserve leading spaces when reading the input_string field. The archive program ID matches mbpp_programs.csv. |
| [external_input_availability.csv](external_input_availability.csv) | 640 | Table 18. One row per archived completion slot and task. A one denotes an extracted or usable input, respectively. |
| [formatter_folds.csv](formatter_folds.csv) | 16 | Appendix L. Numbers of differences, invalid inputs and unresolved outcomes by held-out formatter event and method. |
| [humaneval_programs.csv](humaneval_programs.csv) | 11 | Tables 11 and 23. Original-six method outcomes use suite-policy judgments. Additional-five outcomes require specification support. REJECT = detected, PASS = missed, UNKNOWN = unresolved. |
| [mbpp_programs.csv](mbpp_programs.csv) | 1182 | Tables 15, 16, 19 and 20. One row per program. IDs are local to each panel. The method columns describe definitely eligible programs; a blank cell is outside this comparison. |
| [mixed_allocation.csv](mixed_allocation.csv) | 192 | Appendix M. First mismatch positions for both source sequences and paired credit at a total budget of 32. Blank positions mean no recorded mismatch. |
| [reducer_comparisons.csv](reducer_comparisons.csv) | 24 | Tables 13 and 22. One row per program and reducer variant. The selected input count is per task and includes the base inputs. Coverage, mutation, sample and full denote branch coverage, mutant detection, construction failures and their union. |
| [replay_outcomes.csv](replay_outcomes.csv) | 128 | Appendix K. Paired generator and construction-replay verdicts for each of 128 programs, including the outcome on the starting input. |

Run `shasum -a 256 -c SHA256SUMS` in this directory to verify the CSV files.
