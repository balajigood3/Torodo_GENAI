# Findings: tiny announcement generator

## 1. Bug log

| # | File and function | What was wrong | How found | Fix |
|---|---|---|---|---|
| 1 | `tinygen/ngram.py` – `normalise_time` | Time strings were not converted; AM/PM and dot separators were unsupported. | `test_times`, `test_full_line_with_time` | Added bounded time parsing, 24-hour conversion and validation. |
| 2 | `tinygen/ngram.py` – `normalise_line` | HTML tags remained in the text and times were not normalized. | `test_entities_tags_and_spaces`, `test_full_line_with_time` | Replace tags with spaces and call `normalise_time` after lowercasing. |
| 3 | `tinygen/ngram.py` – `clean_corpus` | Deduplication happened on raw strings, before normalization. | `test_clean_rules`, `test_clean_corpus_size` | Normalize, discard invalid lines, then deduplicate normalized lines. |
| 4 | `tinygen/ngram.py` – `tokenize` | Whitespace splitting kept punctuation attached to words. | `test_tokenize`, `test_round_trip_on_corpus` | Use the provided regular expression to keep times and contractions while splitting punctuation. |
| 5 | `tinygen/ngram.py` – `NGramModel.prob` | Add-k denominator omitted vocabulary size `V`. | `test_probabilities_sum_to_one` | Use `count(context) + k * len(vocab)`. |
| 6 | `tinygen/ngram.py` – `NGramModel.perplexity` | Used base-10 logarithm rather than natural logarithm. | `test_perplexity_uses_natural_log` | Use `math.log`. |
| 7 | `tinygen/ngram.py` – `apply_temperature` | Divided probabilities by temperature rather than raising them to `1/T`. | `test_temperature` | Apply `p ** (1 / temperature)` then renormalize. |
| 8 | `tinygen/ngram.py` – `top_k_filter` | Function was unimplemented. | `test_top_k` | Keep the k highest probabilities, alphabetical tie-break, renormalize. |
| 9 | `tinygen/ngram.py` – `top_p_filter` | Did not keep the token that crossed the cumulative threshold. | `test_top_p_keeps_the_token_that_reaches_p` | Add each token before checking whether cumulative probability reached p. |
| 10 | `tinygen/metrics.py` – `distinct_n` and `copy_rate` | Both evaluation metrics were unimplemented. | `test_distinct_2`, `test_distinct_n_does_not_join_lines`, `test_copy_rate` | Count within-line n-grams and exact line matches. |
| 11 | `tinygen/fact_check.py` – `parse_announcement`, `check_announcement` | Timetable parsing and claim validation were unimplemented. | Fact-check tests | Extract time, destination, jetty and vessel; compare stated claims against timetable rows. |

The supplied 25 tests pass unchanged (`python -m unittest -v`).

## 2. Cleaning

| Raw lines | Removed: empty | Removed: cut off | Removed: duplicates | Clean lines |
|---:|---:|---:|---:|---:|
| 3200 | 26 | 54 | 2062 | 1058 |

## 3. Perplexity on the held-out lines

| n | k | Perplexity |
|---:|---:|---:|
| 2 | 1.0 | 12.694 |
| 2 | 0.1 | 6.732 |
| 2 | 0.01 | 5.164 |
| 3 | 1.0 | 17.34 |
| 3 | 0.1 | 6.154 |
| 3 | 0.01 | 3.535 |


## 4. Generation (trigram, k = 0.01, 200 lines per setting)

| Setting | Samples | Distinct-2 | Copy rate | Valid | Impossible | No claim | Hallucination rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| greedy | 200 | 0.005 | 0.0 | 200 | 0 | 0 | 0.0 |
| sample_t1.0 | 200 | 0.7227 | 0.01 | 18 | 38 | 144 | 0.6786 |
| sample_t0.5 | 200 | 0.1028 | 0.04 | 44 | 92 | 64 | 0.6765 |
| sample_t1.5 | 200 | 0.9393 | 0.0 | 3 | 5 | 192 | 0.625 |
| top_k5 | 200 | 0.0699 | 0.03 | 36 | 70 | 94 | 0.6604 |
| top_p0.9 | 200 | 0.5705 | 0.015 | 27 | 54 | 119 | 0.6667 |

Examples (one valid and one impossible where available):

**greedy:**
- Valid: the 18:30 ferry to rajhans ghat is delayed by 25 minutes due to heavy traffic on the river.
- Impossible: None found

**sample_t1.0:**
- Valid: the 18:30 ferry to rajhans ghat jaane wali 15:00 an 19:40 fog glasses 15:20 17:00 16:05 rope 09:40 15:20 08:45 board off 10:50 40 fog 17:40 sold cover 10:10 08:40 was 15:10 08:10 13:10 20:15 due it 11:00 green jaane
- Impossible: the 18:30 ferry to ranibagan ghat is delayed by 15 minutes due to heavy traffic on the river.

**sample_t0.5:**
- Valid: the 07:05 ferry to rajhans ghat is delayed by 25 minutes due to a late arrival.
- Impossible: the 11:00 ferry to phulpara ghat.

**sample_t1.5:**
- Valid: passengers for rajhans ghat for box 16:05 passengers shawl kokil delayed heavy doyel wear the yellow coming check school 25 luggage traffic heavy black 11:15 09:10, 15:10 departure 14:00 shed 5 17:00 today 13:50 shimulbari will 16:05 luggage was
- Impossible: passengers for rajhans ghat will leave from passengers a 15:10 15:20 30 13:00 10:40 09:45 06:00 17:00 notebook smoking mv 17:30 12:15 collect 20 of monthly 3 late 12:30 ridden 10:50 08:10 12:15 19:30 10:00 kanakchampa glasses 30 07:10 18:30

**top_k5:**
- Valid: the 18:00 ferry to kalachar ghat is delayed by 10 minutes due to fog.
- Impossible: the 09:00 ferry to rajhans ghat, please board mv machranga. please collect it from the ticket counter at rajhans ghat is delayed by 15 minutes due to an engine check.

**top_p0.9:**
- Valid: the 10:00 ferry to kalachar ghat is delayed by 15 minutes due to low water.
- Impossible: a white pair of glasses was found on mv bulbuli. please collect it from the ticket counter at shimulbari ghat jaane wali 07:05 16:30 06:40 16:05 emergency black 08:40 06:20 due dhyan 17:30 06:00 06:30 emergency engine blue before


## 5. Questions

**Q1.** The lowest held-out perplexity was **3.535** for **n=3, k=0.01**. Perplexity measures how well the model assigns probability to held-out tokens; lower is better on this dataset. With a vocabulary of 275 tokens in the trigram model, k=1 adds a large amount of probability mass to every possible token, including many implausible continuations. A smaller k=0.01 applies much less smoothing and preserves the observed context counts more strongly. The best score here is a corpus result, not proof of factual correctness.

**Q2.** Greedy decoding repeats the same line because it always selects the single most probable next token for each context; the same initial context therefore follows the same deterministic path. The repeated line is **not** an exact training copy: the measured greedy copy rate is **0.0**. The generator's output is identical across runs because no random sampling is used in greedy mode.

**Q3.** The hallucination rates were **0.6765** at temperature 0.5, **0.6786** at 1.0, and **0.625** at 1.5. A lower temperature did **not** make the generator more truthful in these results: 0.5 and 1.0 were nearly equal, and 1.5 was somewhat lower on this particular ratio. The denominator includes only lines that made a time-and-destination claim; many outputs were classified as no-claim. These small differences should not be interpreted as a general truthfulness guarantee.

**Q4.** Example impossible line: **“the 11:00 ferry to phulpara ghat.”** The model starts with a beginning-of-line context, samples `the`, then uses the preceding context `the` to sample `11:00`; it next conditions on `the 11:00` to sample `ferry`, then on `11:00 ferry` to sample `to`, and continues with `ferry to` → `phulpara`, `to phulpara` → `ghat`, and finally the end punctuation. Each choice is based on local word-pair/trigram frequency and sampling, not a lookup that verifies the 11:00 service to Phulpara. The fact checker finds no matching timetable row, so the line is impossible. (The model chooses each token from learned context probabilities; it does not reason about the route.)

**Q5.** The extra experiment changed the model order from trigram (n=3) to four-gram (n=4), keeping k=0.01, sampling and temperature=1.0 fixed. Across 200 generated lines, the four-gram model had distinct-2 **0.8381**, copy rate **0.01**, **26** valid, **35** impossible and **139** no-claim lines; hallucination rate was **0.5738**. Compared with the trigram temperature-1.0 baseline, the four-gram run reduced the measured hallucination rate but had similar exact-copy rate. This is one seeded run; more repetitions would be needed to claim a robust improvement.

**Q6.** This tiny model shows that fluent-looking text can be assembled from locally common word sequences without checking whether the combined claim is true. It learns patterns from examples, not a verified representation of the current ferry timetable. A large language model can have the same broad failure mode: plausible wording is not evidence. Before any announcement is read aloud, its time, destination, jetty, vessel, operating day and current service status should be checked against an authoritative live operations source. A human operator should approve the final announcement, and the system should abstain when a claim cannot be verified.

## 6. People and measures

The kit requests blind ratings of 120 lines (20 per decoding setting) by one reviewer and a second independent rating of 40 lines. The project includes `results/human_review_blinded.csv` for the blind first-pass rating, `results/human_review_key.csv` to restore the hidden settings after rating, and `results/human_ratings.csv` with the required columns. **Human ratings have not been fabricated or completed** because they require actual independent people. Fill the two rating columns for rater_1 on all 120 lines and rater_2 on 40 of those lines, then calculate agreement and compare setting rankings. Until this is done, human agreement and the requested disagreement example are pending.
