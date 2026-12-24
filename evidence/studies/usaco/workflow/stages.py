from jobs import *
from design import ids,prompt
import random,time,traceback
inside=(HERE/'inside.py','/inside.py:ro')
def ready(paths,timeout=1200):
    start=time.monotonic()
    while not all(p.exists() and p.stat().st_size for p in paths):
        if time.monotonic()-start>timeout:raise TimeoutError(str(paths))
        time.sleep(1)
def samples(f,version,seeds,phase):
    out=f/phase;out.mkdir(exist_ok=True)
    rows=json.loads(box(['python','/inside.py','generate',','.join(map(str,seeds))],[(f/(version+'.py'),'/gen.py:ro'),inside],timeout=100))
    save(out/'raw.json',rows)
    verified=json.loads(box(['python','/inside.py','oracle'],[(out/'raw.json','/inputs:ro'),(f/'bin/std','/ref:ro'),(f/'bin/val','/validate:ro'),inside],timeout=210))
    for j,r in enumerate(verified,1):
        (out/f'{j}.in').write_text(r.get('data') or '')
        if 'answer' in r:(out/f'{j}.out').write_text(r['answer'])
    return out
def evaluate(f,sid,suite):
    if (f/(str(sid)+'.compile-error')).exists():return {p.stem:['compile',0] for p in suite.glob('*.in')}
    binary=f/'bin'/str(sid)
    return json.loads(box(['python','/inside.py','judge'],[(binary,'/candidate:ro'),(suite,'/suite:ro'),inside],timeout=250))
def panel(f,suite,sids):
    return {str(s):evaluate(f,s,suite) for s in sids}
def score(f,suite,cs):
    m=panel(f,suite,cs)
    return [len(list(suite.glob('*.out'))),sum(any(v[0]=='wrong' for v in row.values()) for row in m.values())],m
def build(i):
    f=DATA/str(i);cs=read(f/'split.json')['construction'];ready([f/'initial.py',f/'bin/std',f/'bin/val']+[f/'bin'/str(s) for s in cs])
    a=samples(f,'initial',range(8),'feedback')
    m=panel(f,a,cs);save(f/'initial-feedback.json',m)
    feedback=[]
    for j in range(1,9):
        answer=a/f'{j}.out'
        feedback.append(dict(seed=j-1,input_preview=(a/f'{j}.in').read_text()[:250],valid=answer.exists(),expected_prefix=answer.read_text()[:100] if answer.exists() else None,construction_outcomes=[r[str(j)][0] for r in m.values()]))
    q=prompt(f)+'\nYour first generator:\n'+(f/'initial.py').read_text()+'\nExecution feedback on four construction programs (in fixed order), no held-out data:\n'+json.dumps(feedback)+'\nRevise the generator once. Return a complete replacement definition of gen(seed), valid for unseen seeds.'
    (f/'revised.py').write_text(source(model(f,'revised',q)))
    scores={}
    for v in ['initial','revised']:
        suite=samples(f,v,range(100,108),'accept-'+v)
        scores[v],mat=score(f,suite,cs);save(f/('accept-'+v+'.json'),mat)
    version=max(['revised','initial'],key=lambda v:tuple(scores[v]))
    suite=samples(f,version,range(200,232),'final')
    off=f/'official';mat=panel(f,off,cs);save(f/'official-feedback.json',mat)
    fileids=sorted(int(p.stem) for p in off.glob('*.in'));random8=random.Random(20261119+i).sample(fileids,8)
    uncovered=set(mat);greedy=[]
    for _ in range(8):
        j=max((j for j in fileids if j not in greedy),key=lambda j:sum(mat[s][str(j)][0]=='wrong' for s in uncovered))
        greedy.append(j);uncovered={s for s in uncovered if mat[s][str(j)][0]!='wrong'}
    hashes={p.name:sha(p.read_bytes()) for p in sorted(suite.glob('*')) if p.suffix in ('.in','.out')}
    save(f/'freeze.json',dict(version=version,scores=scores,random8=random8,greedy8=greedy,files=hashes,n_valid=len(list(suite.glob('*.out'))),frozen_at=time.time()))
    print(i,'frozen',version,scores,len(hashes)-32,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(6) as ex:list(ex.map(build,ids))
