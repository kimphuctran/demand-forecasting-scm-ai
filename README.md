# Demand Forecasting in SCM with AI

**Kim Phuc Tran · ENSAIT – Université de Lille**  
[Download the lab](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) · [Voir la simulation en français](docs/simulation-fr.jpg)

[![Forecast lab showing four weekly forecasts for black sweaters in Lille, seasonal references, prediction intervals and an editable forecast.](docs/forecast-lab.jpg)](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip)

Unzip the lab, then open `index.html` in your browser. Keep the `data` folder next to it. No installation or account is required. Select **FR** for French.

A retailer sells a recycled-wool sweater in black and beige in Lille, Paris, Lyon, Nantes and Strasbourg. A week with 50 sales could mean 50 requests, or 80 requests and only 50 sweaters available. Which quantity should a forecasting model learn?

Choose a store, colour, issue week and horizon. Write your estimate and reason before revealing sales. Inspect simulated demand separately. Download the journal before closing the page. A positive forecast value added means your intervention reduced absolute sales error.

The Python experiment uses a synthetic panel of 156 weeks and ten series. Each of the final 20 target weeks has four forecasts per series, issued one to four weeks earlier. The browser replays a fixed gradient boosting model with nominal 80% intervals. Actual coverage can differ.

## Reproduce the experiment

Use Python 3.10 or later. Run these commands from the extracted directory.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python forecast.py
```

The last command regenerates the weekly data and browser replay. The model uses only information available at issue time. Realised demand is reserved for a simulation audit.
