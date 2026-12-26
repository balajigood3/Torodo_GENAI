import sys, unittest
from pathlib import Path
from datetime import date
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from grounded_qa import is_valid_notice, search_question

class GroundedQATests(unittest.TestCase):
    def setUp(self):
        self.valid={"number":"JF-01","title":"Bicycle fare","issue_date":"2026-01-01",
                    "start_date":"2026-01-01","end_date":"2026-12-31",
                    "status":"valid","text":"Bicycle fare is 20 rupees on route R1.",
                    "source_file":"notice01.txt"}
    def test_valid_in_date_range(self):
        self.assertTrue(is_valid_notice(self.valid,date(2026,6,1)))
    def test_before_start_invalid(self):
        self.assertFalse(is_valid_notice(self.valid,date(2025,12,31)))
    def test_after_end_invalid(self):
        self.assertFalse(is_valid_notice(self.valid,date(2027,1,1)))
    def test_withdrawn_invalid(self):
        r=dict(self.valid,status="withdrawn")
        self.assertFalse(is_valid_notice(r,date(2026,6,1)))
    def test_draft_invalid(self):
        r=dict(self.valid,status="draft")
        self.assertFalse(is_valid_notice(r,date(2026,6,1)))
    def test_unknown_invalid(self):
        r=dict(self.valid,status="unknown")
        self.assertFalse(is_valid_notice(r,date(2026,6,1)))
    def test_refuses_when_no_valid_notice(self):
        r=dict(self.valid,status="withdrawn")
        import pandas as pd
        result=search_question(pd.DataFrame([r]),"What is the bicycle fare?",date(2026,6,1))
        self.assertEqual(result.answer,"I do not know")
    def test_refuses_unrelated_question(self):
        import pandas as pd
        result=search_question(pd.DataFrame([self.valid]),"What is the weather on Mars?",date(2026,6,1),threshold=0.5)
        self.assertEqual(result.answer,"I do not know")

if __name__=="__main__": unittest.main()
