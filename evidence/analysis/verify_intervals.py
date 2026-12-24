"""Recompute the reported C selection task-bootstrap intervals from frozen builds."""
import json, random, statistics
from pathlib import Path
P=Path(__file__).resolve().parent/'data'
tasks=json.loads((P/'build_selection_compact_data.json').read_text())['tasks']
expected=json.loads((P/'build_selection_result.json').read_text())
assert len(tasks)==162
out={}
for k in (8,16,32):
    effects=[]
    for task in tasks:
        builds=[b['methods']['C'] for b in task['builds']]
        best=max(tuple(b['score']) for b in builds)
        scores=[b['new_fraction'][str(k)] for b in builds]
        chosen=[v for b,v in zip(builds,scores) if tuple(b['score'])==best]
        effects.append(statistics.fmean(chosen)-statistics.fmean(scores))
    rng=random.Random(20260914)
    draws=sorted(statistics.fmean(effects[rng.randrange(162)] for _ in range(162)) for _ in range(10000))
    def quantile(p):
        pos=(len(draws)-1)*p; lower=int(pos)
        return draws[lower]+(pos-lower)*(draws[min(lower+1,len(draws)-1)]-draws[lower])
    ci=[quantile(.025),quantile(.975)]; mean=statistics.fmean(effects)
    want=expected[f'C@{k}']['effect']
    assert abs(mean-want['mean'])<1e-13
    assert all(abs(x-y)<1e-13 for x,y in zip(ci,want['ci95']))
    out[str(k)]={'mean_pp':100*mean,'ci95_pp':[100*x for x in ci]}
print(json.dumps({'status':'PASS','task_clusters':162,'seed':20260914,'resamples_per_budget':10000,'recomputed_budgets':out,'new_model_calls':0,'new_target_executions':0},indent=2))
