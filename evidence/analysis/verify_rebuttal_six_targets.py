"""Reaggregate existing records on the original six-target support; no execution."""
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'data/rebuttal_six_target_archive.json').read_text())
baseline = json.loads((ROOT / 'data/uniform_sampling_result.json').read_text())['target_densities']
ids = {x['artifact_id'] for x in baseline}
rows = data['rows']
assert len(rows) == len(ids) == 6
assert {r['artifact_id'] for r in rows} == ids
raw = {r['artifact_id']: r for r in data['observed_rows']}
tasks = sorted({r['task_id'] for r in rows})
assert len(tasks) == 4
methods = ['C/0', 'C/1', 'C/2', 'B+random', 'B+greedy']
result = {}
for method in methods:
    values = []
    for row in rows:
        p = raw[row['artifact_id']]['packages'][method]
        assert p['policy_status'] == row['policy_methods'][method]
        assert p['supported_status'] == row['methods'][method]
        assert p['receipt_id'] == row['method_evidence'][method]['raw_receipt_id']
        assert len(p['slots']) == 8
        status = p['policy_status']
        assert status in ('REJECT', 'PASS', 'UNKNOWN')
        values.append((row['task_id'], int(status == 'REJECT'), int(status != 'PASS')))
    macro = [sum(sum(Fraction(v[i]) for v in values if v[0] == t) /
                 sum(v[0] == t for v in values) for t in tasks) / len(tasks)
             for i in (1, 2)]
    result[method] = {'definite_detections': sum(v[1] for v in values),
                      'unknown_targets': sum(v[2] - v[1] for v in values),
                      'macro_percent_bounds': [float(100 * v) for v in macro]}
assert [result[m]['definite_detections'] for m in methods] == [5, 3, 5, 3, 4]
assert [result[m]['unknown_targets'] for m in methods] == [0, 2, 0, 0, 0]
assert result['C/1']['macro_percent_bounds'] == [50.0, 75.0]
for x in baseline:
    row = next(r for r in rows if r['artifact_id'] == x['artifact_id'])
    for method, field in [('C/0', 'C_detected'), ('B+random', 'actual_random_detected'),
                          ('B+greedy', 'actual_greedy_detected')]:
        assert (row['policy_methods'][method] == 'REJECT') == x[field]
for row in rows:
    if row['task_id'] == 'HumanEval/124':
        assert row['method_evidence']['C/1']['invalid_or_unknown_original_slots'] == 7
print(json.dumps({'status': 'PASS', 'targets': 6, 'tasks': 4, 'endpoint': 'suite_policy',
                  'methods': result, 'new_model_calls': 0, 'new_program_executions': 0,
                  'warning': 'Post hoc archival extraction; not independent semantic certification or a population CI.'}, indent=2))
