"""Credential-free observed-data recomputation; no target/reference code is executed."""
import json,sys
from math import isclose
from pathlib import Path
from analyze import summary
P=Path(__file__).resolve().parent

def compute(data):
 rows=data['rows'];methods=data['methods'];supported=[r for r in rows if r['semantic_status']=='SUPPORTED'];nondate=[r for r in supported if r['task_id']!='HumanEval/124'];official=[dict(r,methods=r['policy_methods'])for r in rows if r['Bplus_policy_status']=='REJECT']
 groups={k:summary(v,methods)for k,v in [('supported_all',supported),('supported_nondate',nondate),('official_policy',official),('supported_sparse',[r for r in supported if r['sparsity']=='SPARSE'and r['cohort']=='prospective_Bplus_unseen'and r['task_id']!='HumanEval/124']),('supported_sparse_all',[r for r in supported if r['sparsity']=='SPARSE'])]}
 primary=groups['supported_nondate']['metrics'];a=primary['SuiteBoundaryC8']['macro'];b=primary['SuiteBoundary8']['macro'];g=primary['PriorGreedy8']['macro'];diff=[a[0]-b[1],a[1]-b[0]];gdiff=[a[0]-g[1],a[1]-g[0]]
 additions=[r['artifact_id']for r in nondate if r['methods']['SuiteBoundaryC8']=='REJECT'and r['methods']['SuiteBoundary8']=='PASS'];losses=[r['artifact_id']for r in nondate if r['methods']['SuiteBoundaryC8']=='PASS'and r['methods']['SuiteBoundary8']=='REJECT'];depth=[]
 for r in nondate:
  depth.append({'artifact_id':r['artifact_id'],'any_prior_C8_hit':any(s=='REJECT'for s in r['prior_C8'].values()),'new_C32_hit_builds':sum(r['methods'][f'C32/{i}']=='REJECT'for i in range(3)),'boundary32':r['methods']['Boundary32'],'suite_greedy32':r['methods']['SuiteGreedy32'],'new_repeated_depth_family':all(v=='PASS'for v in r['prior_C8'].values())and sum(r['methods'][f'C32/{i}']=='REJECT'for i in range(3))>=2,'unmatched_by_simple32':r['methods']['Boundary32']=='PASS'and r['methods']['SuiteGreedy32']=='PASS'})
 qualified={d['artifact_id']for d in depth if d['new_repeated_depth_family']and d['unmatched_by_simple32']};joint=sorted(set(additions)&qualified);signal=bool(joint)and not losses and diff[0]>0 and gdiff[0]>=0
 return {'decision':'MECHANISM_SIGNAL_REQUIRES_FRESH_CONFIRMATION'if signal else'NO_GO_CURRENT_POOL_OR_SELECTION','primary_selector_macro_difference':diff,'primary_vs_priorgreedy8_difference':gdiff,'nondate_selector_additions':additions,'nondate_selector_losses':losses,'joint_depth_and_selector_additions':joint,'depth':depth,'groups':groups}

def agrees(observed, expected):
    if isinstance(observed, dict):
        return observed.keys() == expected.keys() and all(
            agrees(value, expected[key]) for key, value in observed.items()
        )
    if isinstance(observed, list):
        return len(observed) == len(expected) and all(
            agrees(left, right) for left, right in zip(observed, expected)
        )
    if isinstance(observed, float) and isinstance(expected, float):
        return isclose(observed, expected, rel_tol=0.0, abs_tol=1e-15)
    return observed == expected


if __name__ == '__main__':
    observations = json.loads((P / 'EVALUATION_TABLE.json').read_text())
    result = compute(observations)
    expected = json.loads((P / 'RESULT.json').read_text())
    for key, value in result.items():
        assert agrees(value, expected[key]), key
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else P / 'RECOMPUTED.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': 'PASS_RECOMPUTED_FROM_TABLE', 'decision': result['decision'],
                      'output': str(output)}, indent=2))
