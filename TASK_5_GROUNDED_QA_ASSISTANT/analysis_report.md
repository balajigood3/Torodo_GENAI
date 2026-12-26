# Task 6 analysis report

## Data and method
The supplied kit contains 240 assistant responses: four systems answering the same 60 questions. Three staff raters scored each response, producing 720 human-rating rows, and an automatic judge scored all 240 responses. The human consensus label is the majority of the three binary `is_correct` ratings; the mean of their 1–5 scores is used for the score comparison. System accuracy intervals use 20,000 bootstrap resamples of the 60 question IDs, preserving the paired design across systems.

## Human rater agreement
All three raters agreed on 86.7% of responses. Pairwise percentage agreement was 91.1% on average; pairwise Cohen's kappa values ranged from 0.660 to 0.761. Fleiss' kappa for the three binary correctness ratings was 0.700, indicating substantial but not perfect agreement. Rater 2 had the lowest mean score (3.55/5), compared with 4.00 and 4.02; binary correctness rates were much closer.

## Automatic judge
The judge's correctness flag matched the staff majority on 202 of 240 responses (84.2%), below the 90% trust threshold. It marked 79.2% of answers correct while staff majority marked 85.0% correct. If the judge marked every response correct, it would achieve 85.0% agreement, because that is the share of responses the staff majority called correct. The judge's average numeric score was 3.95, compared with the human average 3.86, a small overall positive bias of +0.09 points. Length analysis reveals a larger problem: for answers over 30 words, the judge's mean score was 4.19 versus a human mean of 3.26, a +0.94-point bias. This shows the judge is too generous to long answers; verbosity can receive credit even when the content is wrong.

## System comparison
| System | Human-majority correct | 95% bootstrap interval | Mean human score | Mean seconds | Within 2 sec | Estimated monthly cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 90.0% (54/60) | 81.7%–96.7% | 4.07/5 | 2.66 | 13.3% | ₹36,000 |
| B | 75.0% (45/60) | 63.3%–85.0% | 3.51/5 | 1.41 | 93.3% | ₹14,000 |
| C | 83.3% (50/60) | 73.3%–91.7% | 3.81/5 | 0.68 | 100.0% | ₹3,200 |
| D | 91.7% (55/60) | 83.3%–98.3% | 4.04/5 | 1.11 | 100.0% | ₹16,800 |

D has the highest observed accuracy, meets all stated numeric constraints, and costs less than the monthly budget. Paired question-bootstrap intervals for D−A and D−C include zero, so the sample does not establish that D is more accurate than A or C. D is clearly better than B in this sample: the D−B paired difference was 16.7%, with a 95% interval 3.3% to 30.0%. The operational recommendation is D because it combines the best observed accuracy with acceptable cost and speed, not because the small sample proves it is statistically superior to every alternative.

## Work still requiring the trainee
The 20-row personal marking sheet is intentionally blank. Complete it before opening the staff/AI comparison outputs, then enter your marks and calculate your personal agreement. The 10-answer free-model trial sheet is also blank because no free model was run in this environment. Run the supplied prompt with a free local model such as Ollama, record its 10 outputs, and do not claim a model experiment was completed until you have done so. The notebook and scripts are provided to make those steps reproducible.
