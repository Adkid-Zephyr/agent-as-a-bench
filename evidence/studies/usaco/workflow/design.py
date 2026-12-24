from common import *
ps=list(map(json.loads,(ARCH/'problems.jsonl').read_text().splitlines()))
subs=list(map(json.loads,(ARCH/'submissions.jsonl').read_text().splitlines()))
ids=read(HERE.parent/COHORT/'design.json')['ids']
def setup(i):
    f=DATA/str(i);f.mkdir(exist_ok=True)
    p=next(x for x in ps if x['cpid']==i)
    rows=sorted([x for x in subs if x['cpid']==i],key=lambda x:rank(x['sid']))
    seen=set();clean=[]
    for r in rows:
        norm=''.join(r['code'].split())
        if norm not in seen and norm!=''.join(p['std_cpp'].split()):clean.append(r);seen.add(norm)
    save(f/'split.json',dict(task=i,division=p['division'],title=p['title'],construction=[r['sid'] for r in clean[:4]],targets=[r['sid'] for r in clean[4:]],archive_count=len(rows)))
    (f/'statement.txt').write_text(p['statement_md'])
    save(f/'meta.json',{k:p[k] for k in ['division','title','problem_number','contest','n_sample_tests','time_limit_s']})
    for name in ['std','val']:(f/(name+'.cpp')).write_text(p[name+'_cpp'])
    for r in clean:(f/(str(r['sid'])+'.cpp')).write_text(r['code'])
def prompt(f):
    return (f/'statement.txt').read_text()+'''\nImplement def gen(seed: int) -> str returning ONE complete input file. Use random.Random(seed), ordinary Python standard library, deterministic output. Up to 100 KB per file, finish in 0.4 seconds. Respect all statement constraints including aggregate limits. Cover diverse feasible structures, boundary cases, traps, and some larger sizes. For T-case formats use 1-6 internal cases. Mix difficulty systematically by seed. Do not use the solution or read stdin, print, access files or network. Only define your function and helpers.'''
if __name__=='__main__':
    for i in ids:setup(i)
    save(DATA/'design.json',read(HERE.parent/COHORT/'design.json'))
    def launch(i):
        f=DATA/str(i);t=model(f,'initial',prompt(f));(f/'initial.py').write_text(source(t));print(i,'initial returned',flush=True)
    with ThreadPoolExecutor(6) as pool:list(pool.map(launch,ids))
