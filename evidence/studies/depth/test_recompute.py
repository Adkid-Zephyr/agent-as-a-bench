import unittest
from recompute import compute
METHODS=['C32/0','C32/1','C32/2','M32/0','M32/1','M32/2','Boundary32','SuiteGreedy32','SuiteBoundary8','SuiteBoundaryC8','PriorGreedy8']
def row(t,hit=False):
 d={'task_id':t,'artifact_id':t,'cohort':'prospective_Bplus_unseen','Bplus_policy_status':'REJECT','semantic_status':'SUPPORTED','sparsity':'SPARSE','prior_C8':{str(i):'PASS'for i in range(3)},'methods':{m:'PASS'for m in METHODS}}
 if hit:
  for m in ['C32/0','C32/1','SuiteBoundaryC8']:d['methods'][m]='REJECT'
 d['policy_methods']=dict(d['methods']);return d
class Metrics(unittest.TestCase):
 def test_genuine_joint_fixture(self):self.assertEqual(compute({'methods':METHODS,'rows':[row('x',True)]})['decision'],'MECHANISM_SIGNAL_REQUIRES_FRESH_CONFIRMATION')
 def test_simple_control_explains_gain(self):
  for control in ['Boundary32','SuiteGreedy32']:
   r=row('x',True);r['methods'][control]='REJECT';self.assertEqual(compute({'methods':METHODS,'rows':[r]})['decision'],'NO_GO_CURRENT_POOL_OR_SELECTION')
 def test_old_unknown_does_not_prove_depth(self):
  r=row('x',True);r['prior_C8']['0']='UNKNOWN';self.assertEqual(compute({'methods':METHODS,'rows':[r]})['decision'],'NO_GO_CURRENT_POOL_OR_SELECTION')
 def test_macro_cluster_not_target(self):
  a=row('x',True);bs=[row('y')for _ in range(3)];d=compute({'methods':METHODS,'rows':[a,*bs]});self.assertEqual(d['groups']['supported_nondate']['metrics']['SuiteBoundaryC8']['macro'],[.5,.5])
if __name__=='__main__':unittest.main()
