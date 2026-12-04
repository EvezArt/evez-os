import unittest
from reactor import experiment, audit
class ReactorTests(unittest.TestCase):
    def test_collision(self):
        rows=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
        self.assertEqual(audit(rows,lambda a,b:a)["empirical_ceiling"],0.5)
        self.assertEqual(audit(rows,lambda a,b:a+b)["empirical_ceiling"],1.0)
    def test_heldout(self):
        r=experiment(42,8000)
        self.assertEqual(r["variants"]["pair"]["test_accuracy"],1)
        self.assertEqual(r["variants"]["sum"]["test_accuracy"],1)
        self.assertLess(r["variants"]["a"]["test_accuracy"],0.55)
    def test_reproducible(self): self.assertEqual(experiment(12,100),experiment(12,100))
if __name__=="__main__": unittest.main()
