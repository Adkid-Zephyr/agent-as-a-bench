"""Container-side runner. The model generator sees no suite, feedback code or target sources."""
import json,sys,subprocess,time,pathlib,resource
from pathlib import Path
def limit():
    resource.setrlimit(resource.RLIMIT_FSIZE,(16<<20,16<<20))
    resource.setrlimit(resource.RLIMIT_AS,(600<<20,600<<20))
def invoke(cmd,input_data=b'',timeout=5):
    t=time.monotonic()
    try:
        with open('/tmp/stdout','wb') as o,open('/tmp/stderr','wb') as e:
            p=subprocess.run(cmd,input=input_data,stdout=o,stderr=e,timeout=timeout,preexec_fn=limit)
        data=Path('/tmp/stdout').read_bytes()
        return ('ok' if p.returncode==0 else 'RE',data,round(time.monotonic()-t,4))
    except subprocess.TimeoutExpired:return 'timeout',b'',round(time.monotonic()-t,4)
def main():
    mode=sys.argv[1]
    if mode=='generate':
        results=[]
        for seed in map(int,sys.argv[2].split(',')):
            status,b,elapsed=invoke(['python','-I','-c',f"import runpy; print(runpy.run_path('/gen.py')['gen']({seed}),end='')"],timeout=1)
            valid=status=='ok' and 0<len(b)<=100000
            try:data=b.decode() if valid else None
            except UnicodeError:data=None
            results.append(dict(seed=seed,data=data,elapsed=elapsed,status=status))
        print(json.dumps(results));return
    if mode=='oracle':
        rows=json.load(open('/inputs'))
        for r in rows:
            if r['data'] is None:continue
            b=r['data'].encode()
            val=invoke(['/validate'],b)[0]
            if val=='ok':
                status,out,dur=invoke(['/ref'],b)
                if status=='ok' and out.split():
                    r['answer']=out.decode();r['ref_seconds']=dur
                else:r['invalid']='reference '+status
            else:r['invalid']='validator '+val
        print(json.dumps(rows));return
    base=Path('/suite');out={}
    files=sorted(base.glob('*.in'),key=lambda p:int(p.stem))
    for p in files:
        answer=p.with_suffix('.out')
        if not answer.exists():out[p.stem]=['invalid',0];continue
        st,data,dur=invoke(['/candidate'],p.read_bytes())
        if st=='ok':st='pass' if data.split()==answer.read_bytes().split() else 'wrong'
        out[p.stem]=[st,dur]
    print(json.dumps(out))
if __name__=='__main__':main()
