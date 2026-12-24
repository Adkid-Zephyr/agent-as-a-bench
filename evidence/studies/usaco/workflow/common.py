import hashlib,json,os,re,subprocess,sys,urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE=Path(__file__).resolve().parent
COHORT=os.environ['USACO_COHORT']
if COHORT not in ('first','third'):raise ValueError('Choose first or third')
DATA=Path(os.environ['USACO_WORK']).resolve()/COHORT
ARCH=DATA.parent/'upstream'
DATA.mkdir(parents=True,exist_ok=True)
MODEL='gpt-5.6-luna'
def read(path):return json.loads(path.read_text())
def save(path,obj):path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def rank(x):return sha(('USACO-20261119-v1:'+str(x)).encode())
def model(folder,phase,prompt):
    dest=folder/(phase+'.response.json')
    if dest.exists():return read(dest)['text']
    key=os.environ['USACO_MODEL_KEY']
    payload=dict(model=MODEL,instructions='You design legal, diverse stdin test generators for a programming benchmark. Return only executable Python source. Do not use files or external packages.',input=prompt,reasoning={'effort':'medium'},service_tier='default',max_output_tokens=9000,store=False,tools=[])
    save(folder/(phase+'.request.json'),payload)
    req=urllib.request.Request(os.environ['USACO_MODEL_BASE'].rstrip('/')+'/responses',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+key})
    with urllib.request.urlopen(req,timeout=220) as resp:r=json.load(resp)
    text='\n'.join(c['text'] for o in r.get('output',[]) for c in o.get('content',[]) if c.get('type')=='output_text')
    save(dest,dict(model=r.get('model'),status=r.get('status'),service_tier=r.get('service_tier'),usage=r.get('usage'),text=text,id=r.get('id')))
    if r.get('model')!=MODEL or r.get('status')!='completed' or not text.strip():raise ValueError('unaccepted model response')
    return text
def source(text):
    blocks=re.findall(r'```(?:python)?\s*\n(.*?)```',text,re.S)
    return blocks[-1] if blocks else text
