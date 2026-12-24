"""Pure-data replay of42 selected packages, using equality-preserving reference digests."""
import json,hashlib
from pathlib import Path
from selector import select,canonical
P=Path(__file__).resolve().parent
inputs=json.loads((P/'SELECTOR_MATRIX.json').read_text())['tasks'];expected=json.loads((P/'SELECTION_EXPORT.json').read_text())['tasks'];count=0
for tid,items in inputs.items():
 for method,key in [('SuiteBoundary8','base_items'),('SuiteBoundaryC8','augmented_items')]:
  actual=select(tid,items[key],8);assert [(x['args'],x['expected'])for x in actual['selected']]==[(x['args'],x['expected'])for x in expected[tid][method]['selected']];count+=1
print(json.dumps({'status':'PASS','construction_only_selectors_replayed':count,'source_or_model_execution':0}))
