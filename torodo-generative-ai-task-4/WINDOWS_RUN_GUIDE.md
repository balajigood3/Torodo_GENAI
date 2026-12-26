# Windows run guide – Task 4

Use this repaired folder rather than the old extracted copy. Open PowerShell in the folder that contains `assistant`, `tests`, `data`, and `run_scenarios.py`.

## 1. Verify Python

```powershell
python --version
python -m compileall -q assistant run_scenarios.py
python -m unittest -v
```

Expected test result:

```text
Ran 44 tests
OK
```

## 2. Resolve Ollama: `Error: upgrade in progress...`

This message is from the Ollama Windows application/service, not from this Python project. Do not repeatedly run `ollama pull` while the upgrade is active.

1. Save work and wait for the Ollama update to finish.
2. Quit Ollama from the Windows system tray.
3. Open Task Manager and check whether Ollama is still updating. Do not end an installer process while it is actively installing.
4. Restart Windows if the update remains stuck.
5. Start Ollama again from the Start menu.
6. In a new PowerShell window, run:

```powershell
ollama --version
ollama list
```

7. If the model is not listed, run:

```powershell
ollama pull llama3.2:3b
```

If the Ollama service is not running, start it using the Ollama application. `ollama serve` can be used when no Ollama server is already running; do not start a second server on the same port.

## 3. Start the chat

```powershell
python -m assistant.agent llama3.2:3b
```

Type a passenger question. To exit, press Enter on an empty line, or type `stop`, `quit`, or `exit`.

## 4. Run the real-model baseline

```powershell
python run_scenarios.py --backend ollama --model llama3.2:3b --label baseline
```

## 5. Review and run V2

Read:

```text
runs\baseline\summary.md
runs\baseline\results.csv
runs\baseline\traces.jsonl
```

Make and document a genuine improvement before running:

```powershell
python run_scenarios.py --backend ollama --model llama3.2:3b --label v2
```

Do not copy baseline results into V2. The two folders must contain separate real model runs.

## 6. Important interpretation

`python -m unittest -v` tests the deterministic Python tools and agent safety logic using scripted models. The scenario runner tests behaviour with a real LLM. Passing 44 offline tests does not guarantee that a particular LLM passes 12 of 24 scenarios. Check `runs\baseline\run_info.json` and `runs\v2\run_info.json` for the actual results.

The booking gate is enforced in Python: the model cannot create a hold by inventing a token. A new confirmation token is issued only after the passenger's explicit YES to the pending hold request.
