# Task 4 – Repair log

## Verified offline result
- Original tests: **44 passed, 0 failed, 0 errors**.
- Tests in `tests/` were not modified.
- Python compilation: passed.

## Repairs made

| Area | Problem | Repair |
|---|---|---|
| Confirmation classification | `classify_confirmation` was unimplemented | Added explicit English and Hinglish yes/no matching; negative phrases are checked first. |
| Argument validation | `validate_args` was unimplemented | Added required-field, unknown-field and strict string/integer checks; booleans are not accepted as integers. |
| Agent loop | `Agent.send` raised `NotImplementedError` | Implemented model/tool loop, tool-result feedback, unknown-tool handling, validation failures, step limit and final response. |
| Booking gate | Model-supplied token could interfere with validation | Model-supplied `confirmation_token` is discarded. A fresh token is issued only after the passenger's explicit YES. |
| Console exit | `stop` was treated as a passenger request | `stop`, `quit`, `exit`, and an empty line now exit the manual chat. |
| Weekday | ISO weekday was mapped to the wrong index | Uses `date.weekday()` for the Mon–Sun timetable mapping. |
| Time filter | Times such as `7:40` were compared as raw strings | Converts times to minutes before comparing. |
| Advisories | Departure results ignored delay, suspension and restrictions | Applies advisories to departures, removes suspended services, calculates expected departure and exposes two-wheeler restrictions. |
| Advisory source data | One legacy advisory date used DD/MM/YYYY | Loader accepts ISO and DD/MM/YYYY date formats. |
| Student fare | Student concession applied on Sundays and holidays | Half fare applies Monday–Saturday except listed holidays. |
| Vehicle capacity | Holds did not check two-wheeler capacity | Checks existing and requested two-wheeler slots. |

## What has not been claimed
- A real Ollama baseline/V2 scenario run has not been completed in this environment.
- The Ollama service's local `upgrade in progress` state must be resolved on the user's Windows computer.
- Scenario pass rate depends on the exact installed Ollama version/model and must be measured from its generated run files.
