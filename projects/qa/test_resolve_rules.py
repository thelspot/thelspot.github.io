import unittest
from resolve_rules import *
class Rules(unittest.TestCase):
    def test_security(self): self.assertEqual(priority('security'),'urgent')
    def test_billing(self): self.assertEqual(priority('billing_failure'),'high')
    def test_other(self): self.assertEqual(priority('account'),'normal')
    def test_viewer(self): self.assertFalse(may_edit('viewer'))
    def test_agent(self): self.assertTrue(may_edit('agent'))
    def test_urgent_edge(self): self.assertTrue(sla_met('urgent',60)); self.assertFalse(sla_met('urgent',61))
    def test_high_edge(self): self.assertTrue(sla_met('high',240)); self.assertFalse(sla_met('high',241))
    def test_normal_edge(self): self.assertTrue(sla_met('normal',1440)); self.assertFalse(sla_met('normal',1441))
    def test_missing(self): self.assertIsNone(sla_met('high',None))
    def test_negative(self):
        with self.assertRaises(ValueError): sla_met('normal',-1)
    def test_reopen(self): self.assertTrue(transition('closed','triaged','agent'))
    def test_invalid_transition(self): self.assertFalse(transition('new','closed','agent'))
    def test_viewer_transition(self): self.assertFalse(transition('new','triaged','viewer'))
if __name__=='__main__': unittest.main(verbosity=2)
