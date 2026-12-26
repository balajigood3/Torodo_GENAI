from __future__ import annotations
import argparse, csv, re
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

COLUMNS = ["number", "title", "issue_date", "start_date", "end_date",
           "status", "text", "source_file"]

def parse_date(value):
    if value is None or str(value).strip() == "":
        return None
    value = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d %B %Y", "%d %b %Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            pass
    try:
        return pd.to_datetime(value, dayfirst=True, errors="raise").date()
    except Exception:
        return None

def is_valid_notice(row, as_of: date) -> bool:
    status = str(row.get("status", "unknown")).strip().lower()
    if status != "valid":
        return False
    start = parse_date(row.get("start_date"))
    end = parse_date(row.get("end_date"))
    # Missing or malformed boundaries are treated conservatively as invalid.
    if start is None or end is None:
        return False
    return start <= as_of <= end

def load_notice_csv(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, dtype=str).fillna("")
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"notices.csv is missing columns: {missing}")
    return df[COLUMNS].copy()

@dataclass
class SearchResult:
    answer: str
    number: str = ""
    sentence: str = ""
    score: float = 0.0
    source_file: str = ""

def sentence_for_question(text: str, question: str) -> str:
    sentences = re.split(r"(?<=[.!?])\s+|\n+", str(text))
    sentences = [s.strip() for s in sentences if s.strip()]
    if not sentences:
        return ""
    # Sentence-level TF-IDF, with the question as the query.
    vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    try:
        mat = vec.fit_transform(sentences + [question])
        scores = cosine_similarity(mat[-1], mat[:-1]).ravel()
        return sentences[int(scores.argmax())]
    except ValueError:
        return sentences[0]

def search_question(df: pd.DataFrame, question: str, as_of: date,
                    threshold: float = 0.12) -> SearchResult:
    valid = df[df.apply(lambda r: is_valid_notice(r, as_of), axis=1)].copy()
    if valid.empty or not question.strip():
        return SearchResult("I do not know")
    texts = valid["title"].fillna("") + " " + valid["text"].fillna("")
    vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    try:
        matrix = vec.fit_transform(texts.tolist() + [question])
    except ValueError:
        return SearchResult("I do not know")
    scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()
    idx = int(scores.argmax())
    score = float(scores[idx])
    if score < threshold:
        return SearchResult("I do not know", score=score)
    row = valid.iloc[idx]
    sentence = sentence_for_question(str(row["text"]), question)
    if not sentence:
        return SearchResult("I do not know", score=score)
    return SearchResult(
        answer=f"{sentence} [Notice {row['number']}]",
        number=str(row["number"]), sentence=sentence,
        score=score, source_file=str(row["source_file"])
    )

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--notices-dir", default="notices")
    p.add_argument("--csv", default="notices.csv")
    p.add_argument("--as-of", required=True, help="YYYY-MM-DD")
    p.add_argument("--threshold", type=float, default=0.12)
    args = p.parse_args()
    csv_path = Path(args.csv)
    if not csv_path.exists():
        print("notices.csv not found. Run src/prepare_notices.py first.")
        return
    df = load_notice_csv(csv_path)
    as_of = date.fromisoformat(args.as_of)
    for _, row in df.iterrows():
        print(row["number"], "VALID" if is_valid_notice(row, as_of) else "NOT VALID")
    while True:
        q = input("\nPassenger question (blank to quit): ").strip()
        if not q:
            break
        result = search_question(df, q, as_of, args.threshold)
        print(result.answer)
        print(f"[TF-IDF score: {result.score:.3f}; source: {result.source_file}]")

if __name__ == "__main__":
    main()
