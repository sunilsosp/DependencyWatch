import unittest
from main import review
class TestDeps(unittest.TestCase):
    def test_canonical(self):
        got=review(["Sample_Pkg==1.0"],[{"package":"sample-pkg","version":"1.0","id":"DEMO-001"}])
        self.assertEqual(got["matches"][0]["advisory"],"DEMO-001")
    def test_unparsed(self):
        self.assertEqual(review(["sample>=1"],[])["unparsed"],["sample>=1"])
