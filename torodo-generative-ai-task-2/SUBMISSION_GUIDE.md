# Submission guide

## Run locally

```bash
python -m unittest -v
python run_experiments.py
python extra_experiment.py
```

The tests are unchanged from the supplied kit. The experiment scripts use only the Python standard library.

## Human review still required

The project includes a shuffled 120-line blind rating sheet at `results/human_review_blinded.csv`. Have reviewer 1 rate all 120 lines for readability (1–5) and invented facts (yes/no). Have reviewer 2 independently rate 40 lines. Do not share `results/human_review_key.csv` with either reviewer until ratings are complete. Transfer ratings into `results/human_ratings.csv`, preserving its columns, and run:

```bash
python analyse_human_ratings.py
```

Update the People and measures section of `FINDINGS.md` with the actual agreement and rankings. Human ratings are intentionally blank in this package; no ratings have been invented.

## Publish to GitHub

1. Create a **public** GitHub repository.
2. Upload/push the contents of this folder, including `.github/workflows/tests.yml`.
3. Confirm the Actions workflow is green and shows 25 tests passing.
4. Open `Task_2_NGram_Text_Generator_and_Evaluation.ipynb` in Google Colab if a Colab link is also required. Upload `data/announcements_train.txt` when prompted.
5. Set the notebook sharing permission to **Anyone with the link – Viewer** and copy the public notebook URL.
6. Submit the public GitHub repository URL (and notebook URL if requested) in Torodo.

A public repository and live Colab share URL must be created from your own GitHub/Google accounts; this package does not claim those external publishing steps have already happened.
