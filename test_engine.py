import unittest
from engine import assess, GATES

class Tests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(assess({})["recommendation"], "NO_GO")
    def test_pass(self):
        self.assertEqual(assess(dict.fromkeys(GATES, "pass"))["recommendation"], "READY_FOR_HUMAN_REVIEW")
    def test_failure(self):
        self.assertIn("security", assess({"security": "fail"})["blockers"])
    def test_invalid(self):
        with self.assertRaises(ValueError): assess({"security": "unknown"})
