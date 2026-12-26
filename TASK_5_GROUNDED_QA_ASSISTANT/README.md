# Task 5: Grounded Q&A Assistant with Citations

This is a runnable Task 5 project scaffold for Jalrekha River Ferries.

## Important source-data note
The Task 5 notice kit (`assistant_rules.md` and the 10 files in `notices/`) was not included with the files available when this package was prepared. Therefore this package does **not** invent notice numbers, dates, fares, routes, or policy text. Add the real files from the Torodo Task 5 kit before treating any answer or evaluation as final.

## Quick start (Google Colab)
1. Upload this project ZIP to Google Drive and unzip it, or upload the source files directly in Colab.
2. Add `assistant_rules.md` and the 10 original notice files to `notices/`.
3. Open `Task_5_Grounded_QA_Assistant.ipynb` in Google Colab.
4. Run all cells. Enter the exact current date when prompted.
5. Review the generated validity table and correct any ambiguous status/date fields by referring to `assistant_rules.md`.
6. Fill in the ten passenger questions and expected notice numbers in the notebook.
7. Save the notebook with outputs and share it using **Anyone with the link**.

## Local run
```bash
python -m pip install -r requirements.txt
python src/grounded_qa.py --notices-dir notices --as-of 2026-12-26
python -m unittest discover -s tests -v
```

## Input notice format
The loader supports `.txt` and `.md` notices. It extracts likely notice number, title, issue/start/end dates and status from common labels. Because source notices may use different layouts, inspect `notices.csv` and manually correct fields using the official source and `assistant_rules.md`.

For structured/manual corrections, edit `notices.csv` after the first run. Required columns:
`number,title,issue_date,start_date,end_date,status,text,source_file`

Accepted statuses: `valid`, `withdrawn`, `draft`, `plan`, `replaced`, `unknown`.
Only records marked `valid` and whose start/end dates include the as-of date are searchable.

## Refusal behaviour
The retrieval system returns `I do not know` when:
- there are no valid notices, or
- the best TF-IDF similarity is below the configurable threshold (default 0.12).

The threshold is a starting point, not a universal truth. Tune it on the practice questions, then record the chosen value and results. Do not treat a high similarity score as proof that the notice answers the question.

## Files
- `Task_5_Grounded_QA_Assistant.ipynb`: Colab notebook with validity filtering, TF-IDF, 10-question evaluation, three model-comparison placeholders and 8–12 sentence report template.
- `src/grounded_qa.py`: reusable retrieval and citation functions.
- `src/prepare_notices.py`: parses original notice files into a reviewable CSV.
- `tests/`: basic tests for validity, retrieval and refusal.
- `notices/`: place the original Task 5 notice files here.
- `reports/`: output location.

## Free language-model comparison
The notebook includes an optional Ollama cell. It uses a locally installed Ollama model (for example `llama3.2:3b`) and does not require a paid API key. If Ollama is unavailable, complete the retrieval-only answers and clearly mark the model comparison as not run. Never claim the model was tested if it was not.
