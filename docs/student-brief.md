# Student brief · The four-week forecast

Kim Phuc Tran · ENSAIT – Université de Lille

[Course home](../README.md) · [Français](guide-fr.md) · [Data and protocol](protocol.md)

You are the forecasting team for a retailer of recycled-wool sweaters. The planning team wants the next four weeks of requirements by store and colour, plus one number for the chain. The register measures fulfilled sales. It says little about customers who left empty-handed. Your first responsibility is to state precisely what each number forecasts.

Work individually or in pairs. A suggested schedule splits practical 02 between two sessions.

| Session | Sequence | Stop when |
|---|---|---|
| 1 · 120 minutes | 01 (65 min), journal (30 min), 02 A–B (25 min) | Model choices and journal entries are fixed. The first demand audit is complete. |
| 2 · 120 minutes | 02 C–D (30 min), 03 (90 min) | You can defend a release, a restricted use or a decision to withhold. |

## 01 · Commit to a forecast protocol

Use the [first notebook](../notebooks/01_issue_time.ipynb). The retailer commits to discount plans four weeks ahead. Realised weather and final stock are unavailable at forecast time. Prepare a small table of sources for a single four-week path. Give each input its latest permissible date.

1. Mutate the future at two cutoffs for each of the four horizons. Demonstrate that valid predictors stay unchanged. Include one intentionally invalid predictor that the check detects.
2. Keep the validation rows identical across candidates. Give the first and second WAPE and the gap in percentage points at each horizon. Save your selection before examining the test. The supplied tie rule sorts model names alphabetically.
3. Isolate the contribution of the promotion plan with paired errors. Compare both validation blocks, then compare promoted and regular weeks. Explain why this evidence is insufficient to set a price.

## Forecast journal

Open the [ZIP](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip), extract everything and open `index.html`. Use a fresh session. Assign one store–colour pair to each team. For comparability, use the same series for three successive trials.

| Trial | Week just closed, labelled by Monday | Horizon | Target Monday |
|---|---|---|---|
| 1 | 4 August 2025 | 1 | 11 August 2025 |
| 2 | 11 August 2025 | 2 | 25 August 2025 |
| 3 | 25 August 2025 | 4 | 22 September 2025 |

For each trial, read the planned discount, the model estimate, the interval and the seasonal reference. Record a number and a reason **before** revealing sales. Keeping the model is a valid choice. After locking, record the absolute errors, reveal simulated demand and advance to the next eligible origin. Download the journal before reloading.

The sales score for a human adjustment is

$$
\mathrm{FVA}=|y-\hat y_{\mathrm{model}}|-|y-\hat y_{\mathrm{planner}}|.
$$

If the model gives 42, the planner 45 and the register 47, FVA is 3 units. Recalculate one journal entry. Report the mean across all three trials, including unchanged forecasts. Discuss the evidence a planner would need before adopting a permanent adjustment rule. The replay is a learning exercise. The results are visible in the distributed data, and three choices cannot establish a general advantage.

## 02 · Test whether the target changes the answer

Use [02](../notebooks/02_censored_demand.ipynb). Export the 800 forecast records before joining simulator demand. Trace one target across four origins, then one origin across four targets. Identify which group can be summed.

Count unmet units on unique store–colour–target rows. Score the same predictions against observed sales and simulated demand. Show MAE and signed bias by horizon and capacity flag. Explain why excluding capped weeks may select easier cases. For the revision exercise keep the model family fixed. Separate the value of more recent information from the journal’s human edits.

## 03 · Defend a release

Use [03](../notebooks/03_uncertainty.ipynb). The planning window spans three weeks of lead time and one week between reviews.

- Verify one interval radius by hand. Report coverage, width and the number of cases per horizon. Identify the weakest store, then check whether its shortfall is concentrated in one colour or period.
- Compare the interval calibrated on four-week errors with the sum of weekly bounds. Repeat on non-overlapping origins. Explain the reduction in evidence.
- Contrast bottom-up aggregation with proportional reconciliation. Measure errors at both the store–colour level and the chain level. A smaller consistency gap alone cannot establish greater accuracy.
- Document one operational warning. Freeze a threshold on validation data. Report when the warning would first have been observable, what forecast you would restrict and who can approve a restart.

## What to turn in

Submit the edited notebooks, your journal CSV and the six exports generated in `outputs/`. Attach a completed [release note](release.md) of up to one page, with one figure and one compact table. Preserve the seed, package versions and the original forecast keys. Save Colab output files before disconnecting. Use the course submission channel for assessed work.

| Evidence | Points out of 20 |
|---|---:|
| Issue-time inputs, future mutation and failing control | 4 |
| Matched validation, frozen choices and promotion ablation | 3 |
| Three justified journal entries and one independently verified FVA | 2 |
| Censoring, distinct denominators and revision analysis | 4 |
| Coverage, width and four-week uncertainty | 3 |
| Chain coherence and accuracy at both levels | 2 |
| Dated warning, scope of use and reproducibility | 2 |

Marks reward the evaluation design and interpretation. There is no bonus for beating the reference model. If you used generative AI, identify one suggestion, the check you performed and any correction.

## Optional launch challenge

Use [04](../notebooks/04_launch.ipynb) independently. Forecast the first four weeks of the Sage colour in all five stores. Compare three and seven historical analogues with a pooled forest on twelve earlier launches. Keep all stores of a launch together. Save `sage_forecast.csv` before revealing outcomes. Explain how a model can estimate total volume well while placing the peak in the wrong week.
