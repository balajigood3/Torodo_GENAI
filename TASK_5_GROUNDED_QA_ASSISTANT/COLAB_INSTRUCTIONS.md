# Colab instructions

1. Upload the ZIP to Colab and extract it:
```python
from google.colab import files
uploaded = files.upload()  # choose TASK_5_GROUNDED_QA_ASSISTANT.zip
import zipfile, io
with zipfile.ZipFile(io.BytesIO(next(iter(uploaded.values())))) as z:
    z.extractall('/content/task5')
%cd /content/task5/TASK_5_GROUNDED_QA_ASSISTANT
```
2. Upload official source files into `notices/` and upload `assistant_rules.md` into the project root.
3. Install requirements and prepare the CSV:
```python
!pip install -r requirements.txt
!python src/prepare_notices.py notices
```
4. Open `notices.csv`; manually verify all metadata and status against the official rules. Do not leave unknown statuses if the source provides the answer.
5. Run the notebook or the command in README.
6. Share the notebook using General access → Anyone with the link → Viewer.
