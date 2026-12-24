"""Independent data-only reconstruction of manuscript headline quantities."""
import json, hashlib, math
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parent;D=P/'data';checks=[]
def read(n): return json.loads((D/n).read_text())
def frac(x): return F(str(x)).limit_denominator(10**8)
def equal(a,b,name):
 if isinstance(a,(list,tuple)):
  assert len(a)==len(b),name
  assert all(abs(float(x)-float(y))<1e-11 for x,y in zip(a,b)),(name,a,b)
 else: assert abs(float(a)-float(b))<1e-11,(name,a,b)
 checks.append(name)
def avg(xs): return sum(xs,F(0))/len(xs)
r=read('build_selection_result.json')['C@32'];a=read('build_selection_acceptance_ablation.json')['32'];rows=read('build_selection_compact_data.json')['tasks']
uni=[];joint=[];accepted=[];oracle=[];tied=diff_tied=positive=negative=0
for t in rows:
 builds=[b['methods']['C'] for b in t['builds']]
 values=[frac(b['new_fraction']['32']) for b in builds]
 scores=[tuple(b['score']) for b in builds];top=max(scores)
 u=avg(values);j=avg([v for v,s in zip(values,scores) if s==top]);aa=[v for v,b in zip(values,builds) if b['accepted']]
 uni.append(u);joint.append(j);accepted.append(avg(aa or values));oracle.append(max(values))
 tied+=len(set(scores))==1;diff_tied+=len(set(scores))==1 and len(set(values))>1
 positive+=j>u;negative+=j<u
for key,val in [('uniform',avg(uni)),('selected',avg(joint)),('oracle',avg(oracle))]:equal(val,r[key],'selection_'+key)
equal(avg(joint)-avg(uni),r['effect']['mean'],'selection_gain')
equal(avg(accepted)-avg(uni),a['acceptance_effect']['mean'],'acceptance_gain')
equal(avg(joint)-avg(accepted),a['coverage_increment_effect']['mean'],'additional_coverage_gain')
equal((avg(accepted)-avg(uni))/(avg(joint)-avg(uni)),a['acceptance_fraction_of_joint_gain'],'acceptance_share')
equal([len(rows),tied,diff_tied,positive,negative],[162,128,22,14,0],'selection_task_counts')
x=read('prospective_panel_result.json');equal([x['tasks'],x['targets'],x['completed_operations']],[20,120,1264],'prospective_counts')
for name,value in x['metrics'].items():
 reconstructed=[avg([frac(t['metrics'][name][side]) for t in x['per_task']]) for side in [0,1]]
 equal(reconstructed,value['macro'],'prospective_panel_task_aggregation_'+name)
equal(x['metrics']['complement_joint']['macro'],[0,F(1,45)],'primary_identification_bound')
for name in ['uniform','accepted_only']:equal(x['metrics']['complement_joint_minus_'+name]['macro'],[0,0],'primary_zero_increment_'+name)
equal(x['metrics']['detection_joint_minus_boundary']['macro'],[F(1,90),F(13,360)],'secondary_boundary_contrast')
remaining=[t for t in x['per_task'] if t['task_id']!='HumanEval/124']
for name,want in [('detection_joint_minus_boundary',[F(-1,171),F(7,342)]),('detection_joint_minus_uniform',[0,0])]:
 got=[avg([frac(t['metrics'][name][side]) for t in remaining]) for side in [0,1]];equal(got,want,'omit_HE124_'+name)
c=read('prospective_panel_uncertainty_decomposition.json')['categories'];equal(sum(F(v['primary_upper_contribution']) for v in c.values()),F(1,45),'upper_bound_decomposition')
ret=x['secondary_policy_retention'];equal([ret['targets'],ret['tasks']],[4,2],'conditional_support')
equal(ret['metrics']['detection_joint_minus_boundary']['macro'],[F(1,3)]*2,'conditional_macro')
equal(ret['metrics']['detection_joint_minus_boundary']['micro'],[0,0],'conditional_micro')
core=read('core_data.json')['residual'];equal([core['selected_candidates'],core['full_Bplus_counts']['REJECT'],core['spec_supported_targets'],core['unresolved_remaining_targets']],[81,63,1,17],'residual_accounting')
dev=read('compression_independent.json');new=read('codellama_retention_result.json')
for method,n_dev,n_new in [('C',9,5),('B+random',14,3),('B+greedy',14,4)]:
 equal(dev['methods'][method]['U_counts']['REJECT'],n_dev,'development_detection_'+method)
 equal(new['metrics'][method]['U_counts']['REJECT'],n_new,'producer_detection_'+method)
 equal(dev['methods'][method]['U_macro'],F(5,7),'development_macro_'+method)
equal(round(float(100*(1-F(math.comb(1001-4,8),math.comb(1001,8)))),2),3.16,'rare_witness_probability_rounded_percent')
exact=read('uniform_sampling_result.json')['joint_uniform_reference']['lower']
dist=exact['distribution']
equal(sum(F(v['exact_probability']) for v in dist),1,'exact_sampling_probability_mass')
equal(sum(v['detections']*F(v['exact_probability']) for v in dist),exact['expected_target_detections'],'exact_sampling_expected_count')
equal(sum(frac(v['macro'])*F(v['exact_probability']) for v in dist),exact['expected_macro'],'exact_sampling_expected_macro')
equal(sum(F(v['exact_probability']) for v in dist if v['detections']>=5),exact['probability_detections_at_least_C5'],'exact_sampling_count_tail')
equal(sum(F(v['exact_probability']) for v in dist if v['macro']>=.75),exact['probability_macro_at_least_C75'],'exact_sampling_macro_tail')
for item in read('SOURCE_MAP.json'):
 assert hashlib.sha256((P/item['file']).read_bytes()).hexdigest()==item['sha256'],item['file']
checks.append('all_packaged_source_hashes')
print(json.dumps({'status':'PASS','checks':len(checks),'details':checks,'new_model_requests':0,'candidate_source_executions':0},indent=2))
