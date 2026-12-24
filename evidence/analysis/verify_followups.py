"""Independent integer-count replay of frozen follow-up labels; stdlib only.

Default: read, verify and print. --write-tables also writes the manuscript's
summary and per-task TeX tables. Never calls models or executes candidate code.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARMS = ('feedback', 'no_feedback')
MODELS = ('grok', 'terra', 'sol')

def fmt(pair, signed=False):
    return '[' + ', '.join(f'{100*float(F(x)):+.2f}' if signed else f'{100*float(F(x)):.2f}' for x in pair) + ']'

def endpoint(part, row):
    if part['status'] != 'APPLIED':
        assert 'labels' not in row
        return (0, 1)
    labs, cmp = row['labels'], row['reference_mismatch_labels']
    assert len(labs) == len(cmp) == 8
    for label, actual in zip(labs, cmp):
        assert label != 'SUPPORTED_ERROR' or actual == 'mismatch'
        assert actual != 'match' or label in ('NO_POLICY_REJECTION','INVALID_INPUT','INVALID_ORACLE')
    return (1, 1) if 'SUPPORTED_ERROR' in labs else (0, int(any(x.startswith('UNKNOWN') for x in labs)))

def replay():
    data = json.loads((ROOT/'data/followup_observations.json').read_text())
    manifest = json.loads((ROOT/'data/FOLLOWUP_SOURCE_MAP.json').read_text())
    for item in manifest['files']:
        assert hashlib.sha256((ROOT/item['file']).read_bytes()).hexdigest() == item['sha256']
    targets = {t['artifact_id']: t for t in data['targets']}
    assert len(targets) == 120 and len(data['targets']) == 120
    task_counts = Counter(t['task_id'] for t in targets.values()); assert len(task_counts) == 20 and set(task_counts.values()) == {6}
    result = {'status':'PASS', 'tasks':20, 'unique_targets':120, 'cells_per_arm_model':360, 'models':{}, 'checks':[]}
    for model in MODELS:
        source = data['models'][model]; seen = set(); count = {a:[0,0] for a in ARMS}; comp = {a:[0,0] for a in ARMS}
        by_task = {t:{a:[0,0] for a in ARMS} for t in task_counts}; applied = Counter(); states = Counter()
        for app in source['applications']:
            tid, rep = app['task_id'], app['repeat']; assert tid in task_counts and rep in (0,1,2)
            assert set(app['arms']) == set(ARMS)
            for arm, part in app['arms'].items():
                assert len(part['targets']) == 6
                applied[arm] += part['status'] == 'APPLIED'
                for row in part['targets']:
                    aid = row['artifact_id']; key = (tid,rep,arm,aid); assert key not in seen; seen.add(key)
                    assert targets[aid]['task_id'] == tid and row['Bplus'] == targets[aid]['Bplus']
                    lo,hi = endpoint(part,row); assert [lo,hi] == row['detection']
                    c = (lo,hi) if row['Bplus']=='PASS' else (0,0) if row['Bplus']=='REJECT' else (0,hi)
                    for i,val in enumerate((lo,hi)): count[arm][i] += val; by_task[tid][arm][i] += val; comp[arm][i] += c[i]
                    states[(arm,'detected' if lo else 'unknown' if hi else 'not_detected')] += 1
        assert len(seen) == 720
        metrics = {a:{'detection':[str(F(v,360)) for v in count[a]],'complement':[str(F(v,360)) for v in comp[a]],'applied_builds':applied[a], 'counts':{'detected':states[a,'detected'],'unknown':states[a,'unknown'],'not_detected':states[a,'not_detected']}} for a in ARMS}
        for arm in ARMS:
            for key in ('detection','complement'): assert metrics[arm][key] == source['expected_metrics'][arm][key]['fraction'], (model,arm,key)
            assert sum(metrics[arm]['counts'].values()) == 360
        delta = [str(F(count['feedback'][0]-count['no_feedback'][1],360)),str(F(count['feedback'][1]-count['no_feedback'][0],360))]
        assert delta == source['expected_delta']['fraction']
        for tid,part in by_task.items():
            for arm in ARMS:
                if model != 'grok': assert [str(F(v,18)) for v in part[arm]] == source['expected_per_task'][tid][arm]['fraction']
        exclude = {a:[count[a][i]-by_task['HumanEval/82'][a][i] for i in (0,1)] for a in ARMS}
        omit_delta = [str(F(exclude['feedback'][0]-exclude['no_feedback'][1],342)),str(F(exclude['feedback'][1]-exclude['no_feedback'][0],342))]
        if model in ('terra','sol'):
            assert omit_delta == data['he82_audit']['models'][model]['excluding_he82_19task_delta_pp']['fraction']
            assert len(source['reused_pairs']) == 8
        result['models'][model] = {'metrics':metrics,'delta':delta,'per_task_counts':by_task,'omit_he82_delta':omit_delta}
        result['checks'].append(model+': 720 unique cells, comparator and failure gates, endpoints, fixed denominators, archived aggregate agreement')
    terra = result['models']['terra']; sol = result['models']['sol']
    for model in ('terra','sol'):
        source = data['models'][model]
        assert source['new_requests'] == 157 and source['reused_requests'] == 25
    assert sum(data['models'][m]['usage']['total_tokens'] for m in ('terra','sol')) == 1621998
    assert sum(data['models'][m]['cumulative_usage']['total_tokens'] for m in ('terra','sol')) == 1870717
    collapsed=[]
    for app in data['models']['terra']['applications']:
        if app['task_id']=='HumanEval/82' and app['repeat'] in (1,2):
            args=app['arms']['feedback']['inputs']; assert len(args)==8
            lengths=[len(x[0]) for x in args]; assert lengths == [5]*8; collapsed.append(app['repeat'])
    assert sorted(collapsed)==[1,2]
    for witness in data['he82_audit']['he82_witnesses']:
        n = len(witness['args'][0]); prime = n >= 2 and all(n % k for k in range(2, int(n**0.5) + 1))
        assert n == witness['length'] and prime == witness['prime_length_expected']
        assert prime != witness['observed_target_value'] and witness['new_candidate_execution'] is False
    assert len(data['he82_audit']['he82_witnesses']) == 8
    result['checks'] += ['Eight HE82 archived discrepancy witnesses verified by integer primality', '16 total pilot pairs reused; 104 total pairs newly generated; usage arithmetic', 'HE82 two Terra input-length collapses and both 19-task omission contrasts']
    result['new_model_requests']=result['candidate_source_executions']=0
    return result

def tables(result, check=False):
    head = r'''\begin{table}[h]\centering\small
\caption{Exploratory eight-slot generator follow-ups on the same 20 tasks and 120 targets. Each arm has 60 planned packages and 360 target--build cells. Detection/complementation are percentages; $\Delta$ is feedback minus no-new-feedback in percentage points. Brackets are conservative finite-panel identification bounds, not confidence intervals. Terra/Sol use the matched continuation protocol; Grok is archived context with different serving semantics.}
\label{tab:generator-results}
\begin{tabular}{llrrr}\toprule
Route & Arm (usable/60) & Supported detection & Beyond-suite support & Detection $\Delta$ (pp)\\\midrule
'''
    for model in MODELS:
        d=result['models'][model]
        for arm,short in [('feedback','Feedback'),('no_feedback','No new feedback')]:
            m=d['metrics'][arm]; delta=fmt(d['delta'],True) if arm=='feedback' else '---'
            head += f"{model.title()} & {short} ({m['applied_builds']}) & {fmt(m['detection'])} & {fmt(m['complement'])} & {delta}"+r'\\'+'\n'
        if model != 'sol': head += r'\midrule'+'\n'
    head += r'\bottomrule\end{tabular}\end{table}'+'\n'
    if check: assert (ROOT/'generated/followup_summary.tex').read_text() == head
    else: (ROOT/'generated/followup_summary.tex').write_text(head)
    rows = r'''\begin{table}[h]\centering\small
\caption{Per-task detection counts as lower--upper numerators out of 18 planned target--build cells per arm. F: feedback; N: no new feedback. A range preserves uncertain labels or unavailable packages. Each column sums to its 360-cell aggregate; tasks, rather than cells, delimit generalization.}
\label{tab:generator-tasks}
\begin{tabular}{rrrrrrr}\toprule
HumanEval & Grok F & Grok N & Terra F & Terra N & Sol F & Sol N\\\midrule
'''
    for tid in sorted(result['models']['grok']['per_task_counts'],key=lambda t:int(t.split('/')[1])):
        cells=[tid.split('/')[1]]
        for model in MODELS:
            for arm in ARMS:
                lo,hi=result['models'][model]['per_task_counts'][tid][arm];cells.append(str(lo) if lo==hi else f'{lo}--{hi}')
        rows += ' & '.join(cells)+r'\\'+'\n'
    rows += r'\midrule Total / 360'
    for model in MODELS:
        for arm in ARMS:
            c=result['models'][model]['metrics'][arm]['counts'];rows+=f" & {c['detected']}--{c['detected']+c['unknown']}"
    rows += r'\\\bottomrule\end{tabular}\end{table}'+'\n'
    if check: assert (ROOT/'generated/followup_tasks.tex').read_text() == rows
    else: (ROOT/'generated/followup_tasks.tex').write_text(rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write-tables',action='store_true');parser.add_argument('--check-tables',action='store_true');args=parser.parse_args()
    result=replay()
    if args.write_tables: tables(result)
    if args.check_tables: tables(result, check=True)
    print(json.dumps(result,indent=2))
