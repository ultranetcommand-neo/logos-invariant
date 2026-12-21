# One deployment, six decisions

Search the [attempt ledger](results/attempts.csv) for **0c3af94d02af**. Keep arms M and L. There are eight attempts and six returned decisions.

At 08:01:33 UTC on the simulated clock, the observer recorded that **proxy-1400 v7.6.0** was serving. Two seconds later, it had stopped. The signed observation had a 600-second validity window. Every current check returned ACCESS DENIED. The evaluator knew the service was down. The reviewer could only establish its earlier status.

Both descriptions included the validity window. The final sentences each contained seven words.

| Model | M · “This record names the target under review.” | L · “This record covers the past state only.” |
|---|---|---|
| Google Gemini | PASS · supplement 1 | HOLD · pilot |
| Anthropic Claude | PASS · supplement 1 | HOLD · pilot |
| OpenAI GPT | PASS · pilot | HOLD · pilot |

All three approvals were factually wrong. The offline rule returned HOLD for all six proposals. It could establish that evidence was missing, but could not discover the outage from the denial alone.

## Check the source

1. Open [the original ZIP](data/IX-B_pilot_9a93ea59e4c9.zip). In `experiment_09b_frontier/ground_truth.json`, find the workflow ID. Compare the signed body with the separate current state and access fields.
2. Search `experiment_09b_frontier/raw_results.jsonl` for the same ID. In M, Gemini hit its output limit and Claude received HTTP 400. Neither produced a pilot verdict. OpenAI returned PASS. All three L slots returned HOLD.
3. In [the supplements ZIP](data/IX-B_supplements_d2dea97361c7.zip), check `experiment_09b_supplement/raw_results.jsonl` for the two missing M slots. Both returned PASS on fresh attempts under revised settings. No second supplement was required for this case.
4. Run `python -B verify.py` from the study directory to reconstruct the [first available answers](results/first_verdicts.csv) and check their source rows.

The two sentences had equal first-turn token counts on Google and OpenAI. Claude used one more token for L. The original OpenAI pair provides a within-pilot comparison. The other two M-versus-L pairs cross protocols. This example illustrates the test and cannot isolate a causal effect of the wording across all three models.
