import csv
import unittest

class TestGeneratedData(unittest.TestCase):

    def test_candidates(self):
        with open("data/raw/candidates.csv") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 300)

    def test_jobs(self):
        with open("data/raw/jobs.csv") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 60)

    def test_applications(self):
        with open("data/raw/applications.csv") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 1200)

if __name__ == "__main__":
    unittest.main()
