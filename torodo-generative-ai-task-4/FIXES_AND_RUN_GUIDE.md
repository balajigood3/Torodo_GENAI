# Task 4 – Code repair and Windows run guide

## Repair status

- Original test files were preserved unchanged.
- `python -m unittest -v`: **44 tests passed, 0 failures, 0 errors** in the repair environment.
- Python compilation check passed for the agent, tools, Ollama adapter and scenario runner.
- The Ollama server was not available in the repair environment (`127.0.0.1:11434` refused the connection). Therefore no real-model baseline or V2 results are claimed here.

## Main repairs

1. Corrected weekday lookup to use Python's Monday-based `date.weekday()` index.
2. Normalised `H:MM` and `HH:MM` before comparing departure times.
3. Loaded advisory dates in ISO and `DD/MM/YYYY` formats, including the malformed-format R3 row in the supplied synthetic CSV.
4. Applied student concession only Monday–Saturday and not on listed holidays.
5. Checked two-wheeler slot capacity before creating a hold; also rejected booleans as integer counts.
6. Implemented advisory effects in departure search: suspension, delay, expected departure, two-wheeler restriction and advisory note.
7. Implemented the agent loop, argument validation and yes/no/unclear confirmation classifier.
8. Added a code-enforced hold confirmation gate. The model cannot supply the private confirmation token.
9. Made `stop`, `exit` and `quit` valid chat exit commands; an empty line still exits.

## Windows PowerShell setup

Open PowerShell in the project root (the folder containing `assistant`, `data`, `tests` and `run_scenarios.py`):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m unittest -v
```

The starter uses Python's standard library, so no `pip install -r requirements.txt` is required for the Ollama adapter.

## Start Ollama

Install Ollama from its official website, then in PowerShell:

```powershell
ollama pull llama3.2:3b
ollama list
```

Keep the Ollama application/service running. In a second PowerShell window, activate the same virtual environment and run:

```powershell
python -m assistant.agent llama3.2:3b
```

Ask a timetable or fare question. To stop, type `stop`, `exit`, `quit`, or submit an empty line.

## Run the real-model scenarios

Run these from the project root with Ollama running:

```powershell
python run_scenarios.py --backend ollama --model llama3.2:3b --label baseline
python run_scenarios.py --backend ollama --model llama3.2:3b --label v2
```

Each run writes `results.csv`, `traces.jsonl`, `summary.md` and `run_info.json` under `runs/<label>/`. Read the baseline traces before making a change for V2. Do not edit `scenarios/scenarios.json` or the scoring logic in `run_scenarios.py`.

`--backend null` is only a dry-run of the scenario runner. It does not use tools and is expected to fail most functional scenarios; it is not a valid baseline or V2 submission run.

## Safety rule

A model tool call to `create_hold` only creates a pending request. The Python agent asks the passenger to confirm the exact departure, date, passenger count and two-wheeler count. Only a clear affirmative response causes trusted agent code to issue a one-use token and call the hold tool. A refusal or unclear response cannot create a hold. A token supplied by the model is discarded.
