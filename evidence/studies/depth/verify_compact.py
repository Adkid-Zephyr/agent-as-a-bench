import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent;d=json.loads((P/'OBSERVED_MATRIX_COMPACT.json').read_text());cases=d['cases'];n=0;slots=0
for cid,c in cases.items():assert hashlib.sha256(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()==cid
for row in d['rows']:
 for pkg in row['packages'].values():
  n+=1;slots+=len(pkg['case_ids']);assert all(cid in cases and cases[cid]['task_id']==row['task_id']for cid in pkg['case_ids']);assert len(pkg.get('details')or[])<=len(pkg['case_ids'])
assert n==660
print(json.dumps({'status':'PASS_COMPACT_CASE_HASHES','method_target_cells':n,'input_occurrences':slots,'unique_cases':len(cases)}))
