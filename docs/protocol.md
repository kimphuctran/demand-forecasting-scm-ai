# Forecast protocol and data dictionary

[Course home](../README.md) · [Python implementation](../forecast.py) · [Weekly panel](../data/weekly.csv)

## Case and clock

The synthetic retailer sells black and beige recycled-wool sweaters in Lille, Paris, Lyon, Nantes and Strasbourg. A record describes one colour in one store for a full Monday–Sunday week. Week 0 starts on 2 January 2023. Week 155 starts on 22 December 2025. All 1,560 rows are present. There are no returns, substitutions, delayed fulfilment or transfers. Fulfilled sales are gross units.

The retailer closes week $o$ and issues a forecast for week $u=o+h$, with $h$ from 1 to 4. At origin 135 the four targets are 136, 137, 138 and 139. Those four predictions form one path. For target 136 the four origins are 135, 134, 133 and 132. These are revisions for the same quantity.

| Field | Meaning | Availability |
|---|---|---|
| `week`, `monday` | Zero-based week and start date | Calendar known |
| `store`, `color` | Physical outlet and product variant | Fixed catalogue |
| `discount` | Published discount fraction, 0.20 means 20% | Committed four weeks ahead |
| `normal_temp` | Deterministic local temperature normal in °C | Known calendar input |
| `temp` | Realised weekly temperature in °C | At that week's close |
| `capacity` | Maximum units available for sale over the week | Realised at close, excluded as a target-week input |
| `sales` | Minimum of simulated requests and capacity | At close |
| `capped` | 1 when sales equal capacity, including exact equality with demand | At close |
| `demand` | Potential requests before the capacity limit | Simulator audit only, absent from the observed CSV |

Seasonality, a gradual trend, promotions, weather deviations, supply disruptions and local changes in the final season create the exercise. The ten series share calendar events. The generator is a teaching model. It is not a reconstruction of any retailer’s confidential records.

## Permissible predictors

The latest sale is from $o$. The previous and fourth most recent sales come from $o-1$ and $o-3$. The recent control averages $o-3$ through $o$. The seasonal control uses $u-52$. The 52-week convention works for the regular simulated grid and would require calendar checks in a 53-week retail year.

The weather predictor is a synthetic issue-time estimate. It adds the latest observed deviation from normal, multiplied by $0.55^h$, to the known normal at the target. An actual deployment would need archived weather forecasts with issue dates. Calendar features include a simulated holiday event in week 49 of each 52-week cycle. Store and colour indicators represent the known catalogue.

The year-ago sale and 4-week mean are supplied controls. The forest and gradient boosting models are fitted separately for each horizon and share evidence across the ten series. The `no_plan` experiment removes only the planned discount from boosting. `proxy` adjusts capped training labels with a model fitted to uncapped observations. It assumes that uncapped cases transfer to censored ones. That assumption can fail. The simulation makes the error measurable.

## Chronological evaluation

| Purpose | Inclusive target weeks | Last fitted label | Earliest issue | Rows per horizon |
|---|---|---:|---:|---:|
| Validation A | 96–103 | 92 | 92 | 80 |
| Validation B | 104–112 | 100 | 100 | 90 |
| Calibration | 116–132 | 112 | 112 | 170 |
| Test | 136–155 | 112 | 132 | 200 |

Each training set starts at target 52 so the seasonal control exists. Fit once per block and horizon. Calendar and lag inputs advance at each weekly origin. The last fitted model can be reused for calibration and test. Both runs use the same training rows and random seed. Weeks 113–115 and 133–135 allow four-week forecasts to be issued after the previous results have arrived. They can provide lagged observations when their weeks have closed.

The selector pools both validation blocks, then minimises WAPE separately by horizon over recent, seasonal, forest and boost. It uses alphabetical order for exact ties. The ablation and proxy are diagnostics. They do not enter model selection. Calibration and test labels cannot choose the model.

## Error, uncertainty and dependence

With $e=\hat y-y$, bias is the mean of $e$, MAE is the mean of $|e|$ and RMSE is the square root of the mean of $e^2$. All three use sweaters. WAPE is $100\sum |e|/\sum |y|$ in percent and is undefined for an all-zero denominator. Pool absolute errors and volumes before dividing. Averaging store percentages gives different weights.

For each horizon, sort absolute calibration errors. For nominal coverage $p$, choose the error at one-based rank $\lceil(n+1)p\rceil$. Centre the band on the forecast and clip the lower bound at zero. Report empirical coverage and mean width on the test. The browser uses a fixed boosting model and rounded values. The selected notebook model may differ. Shared shocks, repeated targets and changes in the demand process prevent a general coverage guarantee.

For a four-week sum, group by **origin**, store, colour and split. Require exactly one row for each of the four horizons. Calibration uses origins 115–128 and test uses 135–151. That gives 140 and 170 complete paths. Estimate the radius on the path errors themselves. Consecutive paths share three weeks. For a sensitivity check, keep test origins 135, 139, 143, 147 and 151. Even these can share retail events across stores.

## Hierarchy and revision

The chain model learns total sales on a separate weekly table. It uses mean leaf predictors for past sales, seasonality, planned discount and weather, plus calendar terms. Its total is repeated on ten rows. Take one value per origin and horizon.

Bottom-up forecasting sums the ten points. Proportional reconciliation allocates the independent chain total in proportion to each point forecast. If all base points equal zero, assign equal shares. Evaluate both the aggregate and the ten components. New point forecasts need their own error analysis before reusing interval claims.

The automatic revision gain compares absolute errors at horizons 4 and 1 for the same target. In the interactive journal, FVA compares the model with the planner **at the same origin and horizon**. Both use a positive sign for improvement. Neither quantity measures the value of an inventory policy.
