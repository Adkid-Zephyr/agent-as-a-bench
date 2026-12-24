from common import *
def box(command,mounts,rw=False,timeout=120):
    cmd=['docker','run','--rm','--network','none','--cap-drop','ALL','--security-opt','no-new-privileges','--read-only','--pids-limit','64','--memory','800m','--cpus','1','--tmpfs','/tmp:exec,size=140m','-w','/tmp']
    for p,d in mounts:cmd+=['-v',f'{p.resolve()}:{d}']
    cmd+=['python:3.12',*command]
    return subprocess.run(cmd,capture_output=True,timeout=timeout,check=True).stdout
def prepare(i):
    import zipfile
    f=DATA/str(i);p=read(f/'meta.json');roundnum={'First Contest':1,'Second Contest':2,'Third Contest':3}[p['contest']]
    url=f"https://usaco.org/current/data/prob{p['problem_number']}_{p['division'].lower()}_season26contest{roundnum}.zip"
    dest=f/'official';dest.mkdir(exist_ok=True)
    subprocess.run(['curl','-fLs','--retry','2',url,'-o',str(f/'official.zip')],check=True)
    with zipfile.ZipFile(f/'official.zip') as z:
        for name in z.namelist():
            if re.fullmatch(r'\d+\.(in|out)',name):(dest/name).write_bytes(z.read(name))
    return i,len(list(dest.glob('*.in')))
def compile_one(args):
    i,p=args;f=DATA/str(i);out=f/'bin';out.mkdir(exist_ok=True)
    if (out/p.stem).exists():return
    try:box(['g++','-O2','-std=gnu++20','-I/inc','/src.cpp','-o','/binout/'+p.stem],[(p,'/src.cpp:ro'),(DATA/'testlib.h','/inc/testlib.h:ro'),(out,'/binout:rw')])
    except subprocess.CalledProcessError as e:(f/(p.stem+'.compile-error')).write_bytes(e.stderr)
if __name__=='__main__':
    from design import ids
    with ThreadPoolExecutor(6) as ex:print(list(ex.map(prepare,ids)),flush=True)
    sources=[(i,DATA/str(i)/(n+'.cpp')) for n in ('std','val') for i in ids]
    sources +=[(i,DATA/str(i)/(str(s)+'.cpp')) for stage in ['construction','targets'] for i in ids for s in read(DATA/str(i)/'split.json')[stage]]
    with ThreadPoolExecutor(4) as ex:list(ex.map(compile_one,sources))
