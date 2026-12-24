# Demand Forecasting in SCM with AI

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran · ENSAIT – Université de Lille**

[Download the interactive lab](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) · [Guide en français](docs/guide-fr.md) · [Student brief](docs/student-brief.md) · [Start in Colab](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb)

[![Interactive forecast lab in four languages. Four weekly predictions for black sweaters in Lille, seasonal references, prediction intervals and an editable forecast.](docs/forecast-lab.jpg)](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip)

*Select a forecast, record your estimate and reveal the outcome. The image links to the ZIP. Extract it and open `index.html` beside its `data` folder. Choose English, Français, Nederlands or Tiếng Việt in the language menu. English is the default. The simulation runs offline.*

A retailer sells a recycled-wool sweater in black and beige in Lille, Paris, Lyon, Nantes and Strasbourg. A week with 50 sales could mean 50 requests, or 80 requests and only 50 sweaters available. **Which quantity did the model learn to predict?**

The case follows ten weekly series from January 2023 to December 2025. Teams issue forecasts one to four weeks ahead, assess potential demand when shelves empty, and decide which forecasts a supply planner can use. All data are synthetic.

## Practicals

The suggested core takes two 2-hour sessions. The launch exercise is independent. Each notebook contains runnable examples, student experiments, French prompts and submission instructions.

| Activity | Planning question | Evidence | Run |
|---|---|---|---|
| [01 · Issue time](notebooks/01_issue_time.ipynb) · 65 min | How early can the team use a promotion plan? | Data availability test, matched comparison, model choice by horizon | [Colab 01](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb) |
| [Forecast journal](docs/student-brief.md#forecast-journal) · 30 min | Should the planner adjust the model? | Locked forecasts, reasons and forecast value added | [Offline lab](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) |
| [02 · Censored demand](notebooks/02_censored_demand.ipynb) · 55 min | Do the same forecasts perform well against sales and demand? | 800 dated forecasts, paired errors and revision analysis | [Colab 02](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/02_censored_demand.ipynb) |
| [03 · Uncertainty and hierarchy](notebooks/03_uncertainty.ipynb) · 90 min | Can the chain use the four-week total? | Calibrated intervals, store and chain checks, release note | [Colab 03](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/03_uncertainty.ipynb) |
| [04 · New colour](notebooks/04_launch.ipynb) · 75 min optional | Can we forecast a launch before its first sale? | Analogue and pooled learning, volume versus weekly profile | [Colab 04](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/04_launch.ipynb) |

Start with 01 for assessed work. Save the validation choices before looking at test outcomes. For a short demonstration, open the interactive lab directly. In the journal, leaving the estimate blank keeps the model's value. Give a reason and download the CSV before reloading the page.

## How this course fits at ENSAIT

| Prior course | Knowledge brought forward | What this lab assesses |
|---|---|---|
| Algorithmic Thinking | Python, transaction checks, ABC, anomaly detection and basic model comparisons | Challenge a forecast by changing the information available at its issue date |
| Information Systems / Business Analytics | Transaction reconciliation, business indicators, segmentation and dashboards | Separate sales from demand and quantify the effect of censoring on forecast errors |
| [Business Analytics Lab](https://github.com/kimphuctran/business-analytics-lab) | One-step accuracy and downstream inventory or supplier choices | Date every revision, evaluate a four-week path and decide whether to release a forecast |
| [SCM Academy](https://github.com/kimphuctran/scm-academy) | Moving averages, smoothing, seasonality and supply chain fundamentals | Compare direct forecasts across horizons and reconcile store forecasts with the chain |

The observed panel and reference models are provided. Students are assessed on the credibility of a forecast under changing information and supply constraints. The graded work ends with a forecast release for the planning team.

## From lecture to experiment

The case builds on Kim Phuc Tran’s *Prévision des ventes avec de l’IA*, especially slides 21–23 and 32–39, the course handout *Prévision des ventes textiles avec l’intelligence artificielle*, sections 4–10, and the forecasting sequence in *Supply Chain I*.

The ten series, calendar, seasonal reference, tree models, final twenty weeks and bias convention follow the lecture. The simulation is new. It starts with weekly records, makes the information available at each origin explicit and separates latent demand for retrospective evaluation. Results may differ from the classroom example.

[Protocol and data dictionary](docs/protocol.md) · [Assessment and deliverables](docs/student-brief.md) · [Forecast release template](docs/release.md) · [French interface](docs/simulation-fr.jpg)

## Run locally

The interface needs only a modern browser. For local notebooks, use Python 3.10 or later in a fresh environment. Run from the extracted directory.

```bash
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
```

Open the notebooks in order. Each works independently. In a fresh Colab session, notebooks 01–03 retrieve the model code and panel from a fixed public revision and verify both before use. Notebook 04 generates its separate launch catalogue in memory.

### Verify or regenerate

```bash
python -m unittest discover -s tests -v
python forecast.py
```

The second command regenerates `data/weekly.csv` and `data/replay.js` with seed 2026. The saved browser replay uses gradient boosting at every horizon. The notebooks choose a candidate per horizon on validation. Small model differences can arise between library versions. The [reference environment](requirements-reference.txt) records the package versions used to generate the saved replay.

The journal stays in the browser tab until you download it or reload. The application sends no student entries to a server. The published material contains original exercises and simulated data. Course slides, answer keys and company records are excluded.
