import unittest
from recompute import METHODS,macro,recompute
class TestMetrics(unittest.TestCase):
 def row(self,t,status='REJECT',cohort='prospective_Bplus_unseen'):
  return dict(task_id=t,artifact_id=t,cohort=cohort,Bplus_policy_status='REJECT',semantic_status='SUPPORTED',sparsity='sparse',methods={m:status for m in METHODS},policy_methods={m:status for m in METHODS})
 def test_macro_not_micro(self):
  r=[self.row('a')]+[self.row('b','PASS')for _ in range(4)];self.assertEqual(macro(r,'C/0'),[.5,.5])
 def test_inconsistent_pass_label_cannot_supply(self):
  rows=[self.row(x)for x in 'abc']
  rows[0]['Bplus_policy_status']='PASS'
  self.assertEqual(recompute({'rows':rows})['primary']['tasks'],2)
 def test_micro_retains_target_denominator(self):
  from recompute import summarize
  rs=[self.row('a')]+[self.row('b','PASS')for _ in range(4)]
  self.assertEqual(summarize(rs)['micro_intervals']['C/0'],[.2,.2])
 def test_unknown_bounds(self):self.assertEqual(macro([self.row('a','UNKNOWN')],'C/0'),[0.,1.])
 def test_date_cannot_supply_gate(self):
  d=recompute({'rows':[self.row('HumanEval/124'),self.row('a'),self.row('b')]});self.assertEqual(d['decision'],'NO_GO_INSUFFICIENT_PROSPECTIVE_SUPPLY')
 def test_three_seed_not_three_tasks(self):self.assertEqual(recompute({'rows':[self.row('a')for _ in range(3)]})['primary']['tasks'],1)
 def test_equal_controls_no_positive(self):self.assertEqual(recompute({'rows':[self.row(x)for x in 'abc']})['decision'],'NO_GO_CROSS_FAMILY_SUPERIORITY_NOT_SUPPORTED')
 def test_repeated_nondate_gain_positive(self):
  rows=[self.row(x)for x in 'abc']
  for r in rows:
   for m in METHODS:
    if not m.startswith('C/'):r['methods'][m]='PASS'
  self.assertEqual(recompute({'rows':rows})['decision'],'PROCEED_BOUNDED_CROSS_FAMILY_SIGNAL')
if __name__=='__main__':unittest.main()
