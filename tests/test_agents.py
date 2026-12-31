import unittest
from agents import dispatch,review
class Tests(unittest.TestCase):
    def test_candidate(self): self.assertEqual(review([{"action":"allow","source":"any"}])["review_agent"]["count"],1)
    def test_deny(self): self.assertEqual(review([{"action":"deny","source":"any"}])["review_agent"]["count"],0)
    def test_route(self):
        with self.assertRaises(ValueError): dispatch("review","policy","assess",[])
    def test_unknown(self):
        with self.assertRaises(ValueError): dispatch("x","policy","assess",[])
    def test_invalid(self):
        with self.assertRaises(ValueError): review([{"action":"allow","source":"external"}])
    def test_pending(self): self.assertEqual(review([])["review_agent"]["status"],"pending_human_review")
