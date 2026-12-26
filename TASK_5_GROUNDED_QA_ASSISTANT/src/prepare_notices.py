from pathlib import Path
import re, csv, sys
from grounded_qa import COLUMNS

DATE_PAT = r"(\d{1,2}[/-]\d{1,2}[/-]\d{4}|\d{4}-\d{2}-\d{2}|\d{1,2}\s+[A-Za-z]+\s+\d{4})"
LABELS = {
 "number": r"(?:notice\s*(?:no\.?|number|#)|no\.?)\s*[:#-]?\s*([A-Za-z0-9/-]+)",
 "issue_date": rf"(?:issued|issue date|date of issue)\s*[:\-]?\s*{DATE_PAT}",
 "start_date": rf"(?:effective from|valid from|start date|starts)\s*[:\-]?\s*{DATE_PAT}",
 "end_date": rf"(?:effective until|valid until|end date|expires|expiry)\s*[:\-]?\s*{DATE_PAT}",
}
def extract(label, text):
    m = re.search(LABELS[label], text, re.I)
    return m.group(1) if m else ""
def main():
    folder = Path(sys.argv[1] if len(sys.argv)>1 else "notices")
    rows=[]
    for f in sorted(list(folder.glob("*.txt"))+list(folder.glob("*.md"))):
        raw=f.read_text(encoding="utf-8", errors="replace")
        title=next((x.strip("# ").strip() for x in raw.splitlines() if x.strip()), f.stem)
        number=extract("number", raw) or f.stem
        rows.append({
          "number":number,"title":title,"issue_date":extract("issue_date",raw),
          "start_date":extract("start_date",raw),"end_date":extract("end_date",raw),
          "status":"unknown","text":raw,"source_file":f.name
        })
    out=Path("notices.csv")
    with out.open("w",newline="",encoding="utf-8") as fp:
        w=csv.DictWriter(fp,fieldnames=COLUMNS); w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} records to {out}. Review all fields and set status using assistant_rules.md.")
if __name__=="__main__": main()
