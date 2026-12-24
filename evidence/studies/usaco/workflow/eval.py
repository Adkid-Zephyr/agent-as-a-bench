from stages import *
from concurrent.futures import as_completed
def one(args):
    i,s=args;f=DATA/str(i);d=f/'eval';d.mkdir(exist_ok=True)
    dest=d/f'{s}.json'
    if dest.exists():return
    results={}
    for name in ['final','official']:
        results[name]=evaluate(f,s,f/name)
    save(dest,results)
def batch(group):
    args=[(i,s) for i in group for s in read(DATA/str(i)/'split.json')['targets']]
    with ThreadPoolExecutor(5) as pool:
        for fut in as_completed([pool.submit(one,a) for a in args]):fut.result()
    print('batch complete',group,len(args),flush=True)
if __name__=='__main__':
    ready([DATA/str(i)/'freeze.json' for i in ids],timeout=3600)
    for i in ids:
        f=DATA/str(i);freeze=read(f/'freeze.json')
        assert all(sha((f/'final'/name).read_bytes())==h for name,h in freeze['files'].items())
    save(DATA/'global-freeze.json',{i:sha((DATA/str(i)/'freeze.json').read_bytes()) for i in ids})
    for group in ([ids[::2],ids[1::2]] if COHORT=='first' else [ids]):batch(group)
