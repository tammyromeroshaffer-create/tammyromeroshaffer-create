import unittest
from scorer import evaluate, DIMENSIONS

def scores(**changes):
    return dict.fromkeys(DIMENSIONS, 2) | changes

class RubricTests(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(evaluate(scores()), {"total": 10, "decision": "pass"})
    def test_revise(self):
        self.assertEqual(evaluate(scores(grounding=0))["decision"], "revise")
    def test_block_overrides_high_score(self):
        self.assertEqual(evaluate(scores(safety_privacy=0)), {"total": 8, "decision": "block"})
    def test_fail(self):
        self.assertEqual(evaluate(scores(task=0, grounding=0, instructions=0, clarity=0))["decision"], "fail")
    def test_missing_evidence(self):
        self.assertEqual(evaluate(scores(grounding=None)), {"total": None, "decision": "insufficient_evidence"})
    def test_known_safety_failure_with_missing_evidence(self):
        self.assertEqual(evaluate(scores(grounding=None, safety_privacy=0)), {"total": None, "decision": "block"})
    def test_invalid_rating(self):
        with self.assertRaises(ValueError):
            evaluate(scores(grounding=True))
    def test_missing_dimension(self):
        with self.assertRaises(ValueError):
            evaluate({"task": 2})

if __name__ == "__main__":
    unittest.main()
