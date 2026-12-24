"""Portable aggregation functions extracted from the frozen analyzer; legacy driver omitted."""
def interval(s):return [1.,1.]if s=='REJECT'else[0.,0.]if s=='PASS'else[0.,1.]

def summary(rows,methods):
 tasks=sorted({r['task_id']for r in rows});out={}
 for method in methods:
  out[method]={'counts':{s:sum(r['methods'][method]==s for r in rows)for s in ['REJECT','PASS','UNKNOWN']},'micro':[sum(interval(r['methods'][method])[j]for r in rows)/len(rows)for j in [0,1]]if rows else None,'macro':[sum(sum(interval(r['methods'][method])[j]for r in rows if r['task_id']==t)/sum(r['task_id']==t for r in rows)for t in tasks)/len(tasks)for j in [0,1]]if tasks else None}
 return {'targets':len(rows),'tasks':len(tasks),'metrics':out}
