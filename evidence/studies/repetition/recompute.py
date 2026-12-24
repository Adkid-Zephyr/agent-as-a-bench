"""Portable observed-data recomputation. Standard library only; no code execution, API or owner credentials."""
import json,math,sys
from pathlib import Path
METHODS=[f'{m}/{r}'for m in ['C','M+','boundary']for r in range(3)]+['B+random','B+greedy']
def interval(status):return [1.,1.]if status=='REJECT'else[0.,0.]if status=='PASS'else[0.,1.]
def macro(rows,key):
 tasks=sorted({r['task_id']for r in rows})
 if not tasks:return None
 return [sum(sum(interval(r['methods'][key])[j]for r in rows if r['task_id']==t)/sum(r['task_id']==t for r in rows)for t in tasks)/len(tasks)for j in [0,1]]
def contrast(rows,control):
 reps=[]
 for rep in range(3):
  a=macro(rows,f'C/{rep}');b=macro(rows,f'{control}/{rep}')
  reps.append([a[0]-b[1],a[1]-b[0]]if a else None)
 return {'per_repeat':reps,'mean_interval':[sum(x[j]for x in reps)/3 for j in [0,1]]if rows else None}
def summarize(rows):
 rates={m:macro(rows,m)for m in METHODS};contrasts={m:contrast(rows,m)for m in ['boundary','M+']};tasks=sorted({r['task_id']for r in rows})
 loo={t:contrast([r for r in rows if r['task_id']!=t],'boundary')['mean_interval']for t in tasks}
 wins=[]
 for t in tasks:
  rs=[r for r in rows if r['task_id']==t]
  d=contrast(rs,'boundary')['per_repeat'];wins.append({'task_id':t,'positive_repeats':sum(x[0]>0 for x in d),'difference_intervals':d})
 return {'targets':len(rows),'tasks':len(tasks),'macro_intervals':rates,'micro_intervals':{m:[sum(interval(r['methods'][m])[j]for r in rows)/len(rows)for j in [0,1]]if rows else None for m in METHODS},'contrasts':contrasts,'leave_one_task_out_boundary':loo,'task_repeat_wins':wins}
def recompute(data):
 rows=data['rows'];allcohorts={c:[r for r in rows if c=='pooled' or r['cohort']==c] for c in ['prospective_Bplus_unseen','historical_exposed','pooled']};out={}
 for c,rs in allcohorts.items():
  official=[dict(r,methods=r['policy_methods'])for r in rs if r['Bplus_policy_status']=='REJECT'];supported=[r for r in rs if r['semantic_status']=='SUPPORTED' and r['Bplus_policy_status']=='REJECT'];sparse=[r for r in supported if r['sparsity']=='sparse']
  out[c]={'screened_B0_pass':len(rs),'full_Bplus_counts':{s:sum(r['Bplus_policy_status']==s for r in rs)for s in ['PASS','REJECT','UNKNOWN']},'official_U':summarize(official),'supported_U':summarize(supported),'supported_sparse_U':summarize(sparse),'sparse_nonHE124':summarize([r for r in sparse if r['task_id']!='HumanEval/124']),'sparse_supported_targets':[r['artifact_id']for r in sparse]}
 primary=[r for r in allcohorts['prospective_Bplus_unseen'] if r['Bplus_policy_status']=='REJECT'and r['semantic_status']=='SUPPORTED'and r['sparsity']=='sparse'and r['task_id']!='HumanEval/124'];s=summarize(primary);supply=s['tasks']>=3
 if not supply:decision='NO_GO_INSUFFICIENT_PROSPECTIVE_SUPPLY'
 else:
  b=s['contrasts']['boundary'];mp=s['contrasts']['M+'];positive=(b['mean_interval'][0]>=.10 and sum(x[0]>0 for x in b['per_repeat'])>=2 and sum(x['positive_repeats']>=2 for x in s['task_repeat_wins'])>=3 and all(x is not None and x[0]>0 for x in s['leave_one_task_out_boundary'].values())and mp['mean_interval'][0]>0)
  decision='PROCEED_BOUNDED_CROSS_FAMILY_SIGNAL'if positive else'NO_GO_CROSS_FAMILY_SUPERIORITY_NOT_SUPPORTED'
 return {'decision':decision,'primary':s,'cohorts':out,'method_count':len(METHODS),'notes':['UNKNOWN endpoints retained as intervals.','Task is the independence cluster; repeated templates/builds are not independent targets.','Known task panel; no broad population inference or feedback-causality claim.','Specification-supported method hits may differ from official-policy rejections.']}
def main():
 root=Path(__file__).resolve().parent;p=Path(sys.argv[1])if len(sys.argv)>1 else root/'EVALUATION_TABLE.json';d=json.loads(p.read_text());result=recompute(d)
 target=Path(sys.argv[2])if len(sys.argv)>2 else root/'RECOMPUTED.json';target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'decision':result['decision'],'primary_targets':result['primary']['targets'],'primary_tasks':result['primary']['tasks'],'output':str(target)},indent=2))
if __name__=='__main__':main()
