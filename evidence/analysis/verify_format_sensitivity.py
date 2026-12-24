"""Post hoc fixed-denominator credit-withholding analysis; never executes programs."""
import json,hashlib
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parent
source=P/'data/uniform_sampling_result.json';rows=json.loads(source.read_text())['target_densities'];assert len(rows)==6
contested='code-llama-7b_temp_0.8/HumanEval_124/123';assert sum(x['artifact_id']==contested for x in rows)==1
tasks=sorted({x['task_id'] for x in rows});assert len(tasks)==4
fields={'C8':'C_detected','Random8':'actual_random_detected','Greedy8':'actual_greedy_detected'}
def calc(withhold):
 out={}
 for method,key in fields.items():
  values={x['artifact_id']:int(x[key])*(not(withhold and x['artifact_id']==contested)) for x in rows}
  task={t:sum(F(values[x['artifact_id']]) for x in rows if x['task_id']==t)/sum(x['task_id']==t for x in rows) for t in tasks}
  out[method]={'detections':sum(values.values()),'targets':6,'tasks':4,'macro_fraction':str(sum(task.values())/4),'micro_fraction':str(F(sum(values.values()),6)),'task_fractions':{t:str(v) for t,v in task.items()}}
 for control in ['Random8','Greedy8']:out['C8_minus_'+control+'_pp']=float(100*(F(out['C8']['macro_fraction'])-F(out[control]['macro_fraction'])))
 return out
old,new=calc(False),calc(True)
assert [old[m]['detections'] for m in fields]==[5,3,4]
assert [new[m]['detections'] for m in fields]==[4,3,3]
assert [F(new[m]['macro_fraction']) for m in fields]==[F(5,8),F(1,2),F(1,2)]
assert new['C8_minus_Random8_pp']==new['C8_minus_Greedy8_pp']==12.5
print(json.dumps({'status':'PASS','analysis':'post_hoc_fixed_denominator_credit_withholding','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'withheld_target':contested,'original':old,'withheld_all_method_credit':new,'scope':'Diagnostic stress test, not semantic relabeling, independent certification, or statistical confidence bound.','new_model_calls':0,'new_target_executions':0},indent=2))
