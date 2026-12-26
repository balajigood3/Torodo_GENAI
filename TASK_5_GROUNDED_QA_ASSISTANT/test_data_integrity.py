import unittest
from pathlib import Path
import pandas as pd

class DataIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=Path(__file__).resolve().parents[1]/"data"
        cls.r=pd.read_csv(cls.data/"responses.csv")
        cls.h=pd.read_csv(cls.data/"human_ratings.csv")
        cls.j=pd.read_csv(cls.data/"judge_scores.csv")
    def test_240_responses(self): self.assertEqual(len(self.r),240)
    def test_60_questions(self): self.assertEqual(self.r.question_id.nunique(),60)
    def test_four_systems_per_question(self): self.assertTrue((self.r.groupby("question_id").system.nunique()==4).all())
    def test_720_human_ratings(self): self.assertEqual(len(self.h),720)
    def test_three_raters_per_response(self): self.assertTrue((self.h.groupby("response_id").size()==3).all())
    def test_240_judge_scores(self): self.assertEqual(len(self.j),240)
    def test_response_ids_match(self): self.assertEqual(set(self.r.response_id),set(self.h.response_id))
    def test_judge_ids_match(self): self.assertEqual(set(self.r.response_id),set(self.j.response_id))

if __name__=="__main__": unittest.main()
