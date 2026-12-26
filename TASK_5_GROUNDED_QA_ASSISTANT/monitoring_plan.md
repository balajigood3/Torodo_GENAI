# First-month monitoring plan

## Human review sample: 300 answers
Use a risk-stratified sample, not a simple random sample. Review:
- 100 answers flagged by the automatic judge as incorrect, low-confidence, or internally inconsistent.
- 75 answers containing numbers, fares, times, dates, route names, or eligibility conditions.
- 50 answers from newly changed routes, new notices, or recently updated facts.
- 50 answers with unusually long outputs, repeated boilerplate, or claims not present in the approved facts.
- 25 randomly selected answers from the remaining traffic to estimate background quality.

Deduplicate overlapping candidates and fill any unused slots from the random remainder so exactly 300 unique answers are checked. Record the sampling stratum so rates can be weighted if estimating overall performance.

## Metrics to watch daily and weekly
- Human-confirmed correctness and critical-error rate.
- Judge/staff-majority agreement and false-accept rate (judge says correct, staff says wrong).
- Unsupported-number/time/fare claims.
- Refusal rate and correct-refusal rate.
- P50 and P95 latency, plus share within two seconds.
- Cost per 100 answers and projected monthly spend.
- Performance by route, question type, language and answer-length bucket.

## Stop / rollback triggers
Pause automated answers and route to staff if any critical fare, time, safety or eligibility error is confirmed; if a rolling 100-answer audited sample falls below 85% correctness; if judge agreement falls below 90%; if unsupported factual claims appear repeatedly; if P95 latency exceeds the agreed service limit for two consecutive monitoring windows; or if projected monthly spend exceeds ₹22,000. Resume only after root-cause analysis, correction and a fresh human-reviewed validation sample.
