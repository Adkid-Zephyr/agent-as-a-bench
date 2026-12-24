"""Pure-data rebuttal replay; never executes generated samplers or target programs."""
from pathlib import Path
import ast,hashlib,json
from typing import Any,Dict,List,Tuple
P=Path(__file__).resolve().parent

def read(f):return json.loads((P/f).read_text())
cases={x['case']:x['observations'] for x in read('case_audit.json')['cases']}
assert cases['HE12']['expanded_suite']['inputs']==cases['HE12']['expanded_suite']['matches']==936
w=cases['HE12']['witnesses'][0]['outputs'];assert w['target']['value'] is None and w['original_reference']['value']==w['expanded_reference']['value']==''
assert cases['HE124_year']['expanded_suite']['inputs']==1001 and len(cases['HE124_year']['expanded_suite']['mismatch_indices'])==4
w=cases['HE124_format']['witnesses'][0]['outputs'];assert w['target']['value']==w['original_reference']['value'] is True and w['expanded_reference']['value'] is False
matched=read('matched_seed.json');rows=matched['results']
for row in rows:
 assert len(row['slots'])==8
 assert row['valid_slots']==sum(x['args'] is not None for x in row['slots'])
 hits=[]
 for x in row['slots']:
  if x['args'] is None:continue
  o=x['outputs'];good=all(o[k]['status']=='ok' for k in ['target','original_reference','expanded_reference'])
  if good and o['original_reference']['value'] is True and o['expanded_reference']['value'] is True and o['target']['value'] is False:hits.append(x['slot'])
 assert hits==row['supported_year_hit_slots']
 assert [x['seed'] for x in row['slots'][1:]]==[int(hashlib.sha256(f"lifting-full-01/HumanEval/124/{row['run']}/migration/{i}".encode()).hexdigest()[:12],16) for i in range(7)]
assert sum(x['valid_slots'] for x in rows)==35
assert all(read('invalid_slot_identity.json')['result']['exact_match'])
sel=read('reducer_selection.json');evals=read('reducer_results.json');assert evals['selection_freeze']['sha256']==hashlib.sha256((P/'reducer_selection.json').read_bytes()).hexdigest()
node=next(n for n in ast.parse((P/'upstream_minimization.py').read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='greedy_cover')
ns={'Dict':Dict,'List':List,'Any':Any,'Tuple':Tuple};exec(compile(ast.Module(body=[node],type_ignores=[]),'<pinned-pure-greedy>','exec'),ns)
for group,field in [('coverage','coverage_plus'),('mutation','mutation_plus'),('sample','sample_plus')]:
 for tid,m in sel['selection_requirement_maps'][group].items():
  assert not any('code-llama' in v[0] for vs in m.values() for v in vs)
  chosen=ns['greedy_cover'](tid,m,'code-llama')[1];assert chosen==sel['selection'][tid][field]
  assert {tuple(v) for k in chosen for v in m[k]}=={tuple(v) for vs in m.values() for v in vs}
for tid,s in sel['selection'].items():
 union=[]
 for field in ['coverage_plus','mutation_plus','sample_plus']:
  for name in s[field]:
   if name not in union:union.append(name)
 assert union==s['full_plus']
for variant,summary in evals['summary'].items():
 groups={};count=0
 for row in evals['rows']:
  m=row['variants'][variant];observations=m['observations'];flags=[x['reference']['status']=='ok' and (x['target']['status']=='exception' or (x['target']['status']=='ok' and x['target']['value']!=x['reference']['value'])) for x in observations];reject=any(flags);assert flags==[x['reject'] for x in observations];assert reject==m['reject'];count+=reject;groups.setdefault(row['task_id'],[]).append(reject)
  s=sel['selection'][row['task_id']];assert m['input_count']==s['base_count']+len(s[variant])
 assert count==summary['detections']
 assert sum(sum(v)/len(v) for v in groups.values())/len(groups)==summary['macro_retention']
assert evals['summary']['full_plus']['detections']==5
print(json.dumps({'status':'PASS_REBUTTAL_REPLAY','cases':4,'matched_seed_stages':7,'valid_target_calls_recorded':35,'reducer_task_signal_selections':12,'combined_detections':'5/6','macro_retention':0.75,'target_executions':0,'model_calls':0,'scope':'Arithmetic and retained observations; not independent semantic certification or source re-execution.'},indent=2))
