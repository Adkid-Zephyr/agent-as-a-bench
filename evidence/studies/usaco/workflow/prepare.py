"""Download the pinned public inputs into a separate execution workspace."""
from common import ARCH, DATA, HERE, sha
import shutil,subprocess

revision='075e8b5c9990a75e17a4603526cf268aa140d72d'
ARCH.mkdir(parents=True,exist_ok=True)
for name,prefix in [('problems.jsonl','b310eb6b26abd65b'),('submissions.jsonl','7a615ead0a9090ca')]:
    dest=ARCH/name
    if not dest.exists():
        subprocess.run(['curl','-fsSL','--retry','2',f'https://huggingface.co/datasets/horizon-llm/USACO-Judge/resolve/{revision}/{name}','-o',str(dest)],check=True)
    assert sha(dest.read_bytes()).startswith(prefix),name
shutil.copyfile(HERE/'testlib.h',DATA/'testlib.h')
