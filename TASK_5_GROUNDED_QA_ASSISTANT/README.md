# Task 6: LLM Judge Evaluation and Model Choice

This package uses the actual Torodo Task 6 source data. It includes a Colab notebook, reproducible analysis, comparison tables, charts, a decision memo, and templates for the two steps that require your own actions.

## Download / Colab
1. Upload this ZIP to Google Colab and extract it.
2. Open `Task_6_LLM_Judge_Evaluation_and_Model_Choice.ipynb`.
3. Read `data/facts.md`.
4. **First:** complete `my_20_ratings_template.csv` without opening staff/AI scores.
5. Save your 20 marks. Then continue the notebook.
6. Run the optional free-model trial using `judge_prompt.md` and fill `free_model_judge_10_trial_template.csv`.

## Local
```bash
python -m pip install -r requirements.txt
python analyze_task6.py
python -m unittest discover -s tests -v
```

## Main findings from supplied data
- 240 responses across 4 systems and 60 shared questions.
- 720 human ratings from 3 staff members.
- Existing AI judge agreement with staff majority: 84.2%, below 90% required.
- Existing judge gives answers over 30 words about 0.94 score points more than the human average.
- System D: 55/60 correct by staff majority (91.7%), bootstrap 95% interval 83.3%–98.3%, mean 1.11 seconds, 100% within 2 seconds, estimated ₹16,800/month.

## Honest completion notes
The package cannot supply your personal 20 ratings, because those must be made by you before seeing staff marks. It also does not claim a free LLM judge was run; use the included prompt and record your real 10 outputs. The analysis of the supplied human/AI scores and four systems is completed.
