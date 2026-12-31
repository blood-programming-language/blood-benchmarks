import sys,unittest
from bench import compare
class BenchTests(unittest.TestCase):
    def test_matching(self):
        a=[sys.executable,"-c","print(3)"]
        self.assertGreater(compare(a,a,2)["baseline_over_candidate"],0)
    def test_mismatched(self):
        with self.assertRaises(ValueError):compare([sys.executable,"-c","print(3)"],[sys.executable,"-c","print(4)"],1)
