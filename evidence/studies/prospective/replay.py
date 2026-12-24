"""Replay frozen shared-UNKNOWN endpoints from compact audited statuses; no source execution."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import collections,json
METHODS=('C32/0','C32/1','C32/2','Boundary32','SuiteGreedy32')
def avg(v):return sum(v,F(0))/len(v)
def choices(indices):
    return [F(int(i in indices), len(indices)) for i in range(3)]


def target_bounds(bplus, methods, selector):
    """Shared baseline and C endpoints are enumerated once across all comparisons."""
    keys = ['baseline_pass']+list(METHODS)
    sets = [[1] if bplus == 'PASS' else [0] if bplus == 'REJECT' else [0,1]]
    sets += [[1] if methods[k] == 'REJECT' else [0] if methods[k] == 'PASS' else [0,1] for k in METHODS]
    w = choices(selector['joint_indices'])
    a = choices(selector['accepted_only_indices'])
    values = collections.defaultdict(list)
    for outcomes in product(*sets):
        x = dict(zip(keys,outcomes)); c = [F(x['C32/'+str(i)]) for i in range(3)]
        detect = {'joint':sum((wi*ci for wi,ci in zip(w,c)),F(0)),
                  'uniform':avg(c), 'accepted_only':sum((wi*ci for wi,ci in zip(a,c)),F(0)),
                  'boundary':F(x['Boundary32']), 'suite_greedy':F(x['SuiteGreedy32'])}
        for name, val in detect.items():
            values['detection_'+name].append(val)
            values['complement_'+name].append(x['baseline_pass']*val)
        for name in ('uniform','accepted_only','boundary','suite_greedy'):
            values['detection_joint_minus_'+name].append(detect['joint']-detect[name])
            values['complement_joint_minus_'+name].append(x['baseline_pass']*(detect['joint']-detect[name]))
    return {key:[min(v),max(v)] for key,v in values.items()}


if __name__=='__main__':
    x=json.loads(Path(__file__).with_name('compact_statuses.json').read_text());assert len(x['targets'])==120
    count=collections.Counter(t['task_id'] for t in x['targets']);assert len(count)==20 and set(count.values())=={6}
    bounds=[target_bounds(t['Bplus'],t['supported'],x['selectors'][t['task_id']]) for t in x['targets']]
    for metric,expect in x['expected_metrics'].items():
        got=[avg([r[metric][i] for r in bounds]) for i in [0,1]]
        for mode in ['macro','micro']:
            assert all(abs(float(v)-e)<1e-12 for v,e in zip(got,expect[mode])),(metric,mode)
    print('prospective_panel_COMPACT_REPLAY_PASS:120targets/20tasks; primary[0,1/45]; newsource/modelcalls0')
