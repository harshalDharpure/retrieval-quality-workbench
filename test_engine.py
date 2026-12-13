import unittest
from engine import run

class ScenarioTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertTrue(run('baseline')['metrics']['release_allowed'])
        self.assertFalse(run('regression')['metrics']['release_allowed'])
        self.assertEqual(run('regression')['metrics']['unauthorized_results'], ['SECRET'])
        self.assertEqual(run('baseline')['metrics']['recall_at_3'], 1.0)

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError): run("unknown")

if __name__ == "__main__": unittest.main()
