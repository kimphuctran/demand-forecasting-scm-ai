# Vraagvoorspelling met AI in de toeleveringsketen

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran · ENSAIT – Université de Lille**

[Practicum downloaden](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) · [Franse handleiding](docs/guide-fr.md) · [Opdracht](docs/student-brief.md) · [Starten in Colab](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb)

[![Voorspelling voor zwarte truien in Lille voor de komende vier weken](docs/forecast-lab.jpg)](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip)

Klik op de afbeelding, pak het ZIP-bestand uit en open `index.html`. Laat de map `data` ernaast staan. Kies Nederlands in het menu. Het practicum werkt offline.

Een winkelketen verkoopt truien van gerecyclede wol in zwart en beige in Lille, Parijs, Lyon, Nantes en Straatsburg. Als er 50 truien zijn verkocht, was de vraag dan 50 of was er vraag naar 80 met slechts 50 op voorraad? **Welke grootheid heeft het model leren voorspellen?**

De tien gesimuleerde weekreeksen lopen van januari 2023 tot en met december 2025. Voorspel één tot vier weken vooruit, schat de vraag bij een lege voorraad en bepaal welke voorspellingen bruikbaar zijn voor de planning.

## Twee sessies van twee uur

| Activiteit | Opdracht | Openen |
|---|---|---|
| [01 · Voorspeldatum](notebooks/01_issue_time.ipynb) · 65 min | Controleer wanneer de actieplanning beschikbaar is en vergelijk modellen per horizon. | [Colab 01](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb) |
| [Logboek](docs/student-brief.md#forecast-journal) · 30 min | Leg schattingen vast, motiveer aanpassingen en meet wat ze opleveren. | [Offline](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) |
| [02 · Gecensureerde vraag](notebooks/02_censored_demand.ipynb) · 55 min | Vergelijk bij 800 gedateerde voorspellingen de fouten voor verkoop en vraag. | [Colab 02](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/02_censored_demand.ipynb) |
| [03 · Onzekerheid en hiërarchie](notebooks/03_uncertainty.ipynb) · 90 min | Kalibreer intervallen en controleer of de vierweektotalen van winkels en keten overeenstemmen. | [Colab 03](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/03_uncertainty.ipynb) |
| [04 · Nieuwe kleur](notebooks/04_launch.ipynb) · 75 min, optioneel | Vergelijk vóór de eerste verkoop soortgelijke artikelen en een gezamenlijk model voor volume en weekprofiel. | [Colab 04](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/04_launch.ipynb) |

Begin met 01. Leg de validatiekeuzes vast voordat u de testuitkomsten bekijkt. Een leeg vak in het logboek behoudt de modelwaarde. Noteer uw reden en download het CSV-bestand voordat u de pagina vernieuwt. De invoer blijft in het tabblad.

## Leertraject bij ENSAIT

Het practicum bouwt voort op Algorithmic Thinking en Information Systems. Het verbindt beslissingen uit [Business Analytics Lab](https://github.com/kimphuctran/business-analytics-lab) met methoden uit [SCM Academy](https://github.com/kimphuctran/scm-academy). De eindopdracht is een vrijgaveadvies voor de planners.

*Prévision des ventes avec de l’IA* (21–23, 32–39) · *Prévision des ventes textiles avec l’intelligence artificielle* (§§ 4–10) · *Supply Chain I*

De simulatie volgt onder meer de laatste twintig weken van het lesprotocol. De verborgen vraag wordt apart gehouden voor beoordeling achteraf. De uitkomsten kunnen afwijken van het lesvoorbeeld.

[Protocol](docs/protocol.md) · [Beoordeling](docs/student-brief.md) · [Adviesmodel](docs/release.md) · [Franse interface](docs/simulation-fr.jpg)

## Lokaal uitvoeren

Gebruik voor de notebooks Python 3.10 of hoger in een nieuwe omgeving. Voer deze opdrachten uit in de uitgepakte map.

```bash
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
```

In Colab controleren 01 tot en met 03 gegevens en code uit een vaste openbare versie. Notebook 04 maakt eigen gegevens in het geheugen. Voer deze opdrachten uit voor de tests en het opnieuw genereren van de gegevens.

```bash
python -m unittest discover -s tests -v
python forecast.py
```

Met startwaarde 2026 worden `data/weekly.csv` en `data/replay.js` opnieuw gemaakt. De browser gebruikt gradient boosting voor elke horizon. De notebooks kiezen per horizon een model op basis van validatiegegevens. Bibliotheekversies kunnen kleine verschillen opleveren. Bekijk de [referentieomgeving](requirements-reference.txt).
