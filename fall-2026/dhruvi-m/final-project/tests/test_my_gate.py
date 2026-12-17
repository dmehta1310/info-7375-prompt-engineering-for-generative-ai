import unittest
from gate import decide

class MyGateTest(unittest.TestCase):
    def test_404_means_not_yet(self):
        job = {"title": "Data Analyst, SF", "company": "Stripe", "location": "San Francisco", "liveness_http": 404}
        self.assertEqual(decide([job]), "NOT_YET")

