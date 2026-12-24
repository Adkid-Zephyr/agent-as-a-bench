"""Independent portable consistency check of observed cells, densities and semantic hits."""
import json,hashlib,importlib.util
from pathlib import Path
P=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text())
def main():
 table=read(P/'EVALUATION_TABLE.json');matrix=read(P/'OBSERVED_MATRIX.json');sem=read(P/'semantic/SEMANTIC_REVIEW.json');freeze=read(P/'semantic/SEMANTIC_FREEZE.json')
 assert hashlib.sha256((P/'semantic/semantic_rules.py').read_bytes()).hexdigest()==freeze['files_sha256']['semantic_rules.py']
 spec=importlib.util.spec_from_file_location('rules',P/'semantic/semantic_rules.py');rules=importlib.util.module_from_spec(spec);spec.loader.exec_module(rules)
 by={r['artifact_id']:r for r in table['rows']};sr={r['artifact_id']:r for r in sem['records']};assert len(by)==len(matrix['rows'])==66
 cells=0;full=0;failures=0
 for row in matrix['rows']:
  t=by[row['artifact_id']];s=sr[row['artifact_id']];N=0;nf=0
  for part,r in row['full'].items():
   n=r['N'];N+=n;nf+=sum(c in [1,2]for c in (r['cause_codes']or[])[:n]);full+=n
   if r['details']is not None:
    assert len(r['details'])<=n
    for ok,c in zip(r['details'],(r['cause_codes']or[])[:n]):
     if c in [1,2]:assert ok is False
   for item in r['failure_inputs']:
    i=int(item['input_id'].split('/')[1]);assert r['cause_codes'][i]==item['cause_code'];failures+=1
  assert N==s['N']==t['N'];assert nf==s['cause12_count']==t['cause12_count']
  for method,r in row['packages'].items():
   cells+=1;assert r['policy_status']==t['policy_methods'][method];assert len(r['slots'])==8
   slots={x['input_id']:x for x in r['slots']};hits=[]
   for i,c in enumerate(r['cause_codes']or[]):
    if i>=len(r['executed_slot_input_ids'])or c not in [1,2]:continue
    slot=slots[r['executed_slot_input_ids'][i]];judge=rules.classify_input(row['task_id'],row['artifact_id'],slot['args'],c,r['expected_for_executed_slots'][i]);hits.append(judge['status']=='SUPPORTED'and judge['fault_family']in s['fault_family'])
   if any(c in [1,2]for c in r['cause_codes']or[]):assert r['policy_status']=='REJECT'
   status='REJECT'if any(hits)else'PASS'if r['policy_status']=='PASS'else'UNKNOWN'
   assert status==r['supported_status']==t['methods'][method]
 assert cells==726
 result={'status':'PASS','targets':66,'method_target_cells':cells,'full_Bplus_planned_cells':full,'exported_failure_cells':failures,'all_density_numerators_denominators_recomputed':True,'all_method_supported_hits_recomputed':True,'no_source_or_model_execution':True}
 (P/'MATRIX_QA.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
