# Prévoir la demande avec l’IA en gestion de la chaîne logistique

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran · ENSAIT – Université de Lille**

[Télécharger le laboratoire](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) · [Guide en français](docs/guide-fr.md) · [Consignes](docs/student-brief.md) · [Démarrer dans Colab](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb)

[![Prévisions sur quatre semaines pour les pulls noirs à Lille](docs/forecast-lab.jpg)](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip)

Cliquez sur l’image, décompressez l’archive et ouvrez `index.html` en laissant le dossier `data` à côté. Sélectionnez le français dans le menu. Le laboratoire fonctionne hors ligne.

Une enseigne vend un pull en laine recyclée, noir ou beige, à Lille, Paris, Lyon, Nantes et Strasbourg. Si elle vend 50 pulls, a-t-elle reçu 50 demandes, ou 80 demandes avec seulement 50 pulls en stock ? **Qu’a appris le modèle à prévoir ?**

Les dix séries hebdomadaires simulées couvrent janvier 2023 à décembre 2025. Prévoyez la demande à une, deux, trois et quatre semaines, estimez les ventes perdues en cas de rupture et décidez quelles prévisions transmettre à l’équipe de planification.

## Deux séances de deux heures

| Activité | Travail demandé | Ouvrir |
|---|---|---|
| [01 · Date de prévision](notebooks/01_issue_time.ipynb) · 65 min | Vérifier quand le plan promotionnel est disponible et comparer les modèles par horizon. | [Colab 01](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb) |
| [Journal](docs/student-brief.md#forecast-journal) · 30 min | Figer les estimations, justifier les ajustements et mesurer leur valeur ajoutée. | [Hors ligne](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) |
| [02 · Demande censurée](notebooks/02_censored_demand.ipynb) · 55 min | Comparer les erreurs de 800 prévisions datées selon que la cible est la vente ou la demande. | [Colab 02](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/02_censored_demand.ipynb) |
| [03 · Incertitude et hiérarchie](notebooks/03_uncertainty.ipynb) · 90 min | Calibrer les intervalles et vérifier la cohérence du cumul sur quatre semaines entre magasins et réseau. | [Colab 03](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/03_uncertainty.ipynb) |
| [04 · Nouvelle couleur](notebooks/04_launch.ipynb) · 75 min, facultatif | Avant la première vente, comparer les articles analogues et l’apprentissage mutualisé pour le volume et le profil hebdomadaire. | [Colab 04](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/04_launch.ipynb) |

Commencez par 01. Consignez vos choix de validation avant de regarder les résultats de test. Une case vide dans le journal conserve la valeur du modèle. Notez votre justification et téléchargez le CSV avant de recharger la page. Les saisies restent dans l’onglet.

## Parcours ENSAIT

Le cours prolonge Algorithmic Thinking et Information Systems. Il relie les décisions du [Business Analytics Lab](https://github.com/kimphuctran/business-analytics-lab) aux méthodes de [SCM Academy](https://github.com/kimphuctran/scm-academy). Le travail évalué se termine par une note de diffusion des prévisions.

*Prévision des ventes avec de l’IA* (21–23, 32–39) · *Prévision des ventes textiles avec l’intelligence artificielle* (§§ 4–10) · *Supply Chain I*

La simulation reprend notamment les vingt dernières semaines du protocole de cours et distingue la demande latente pour l’évaluation rétrospective. Les résultats peuvent différer de l’exemple en classe.

[Protocole](docs/protocol.md) · [Évaluation](docs/student-brief.md) · [Modèle de note](docs/release.md) · [Interface en français](docs/simulation-fr.jpg)

## Exécution locale

Pour les notebooks, utilisez Python 3.10 ou plus récent dans un environnement vierge. Depuis le répertoire extrait, exécutez les commandes suivantes.

```bash
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
```

Dans Colab, 01 à 03 vérifient les données et le code d’une version publique fixe. Le notebook 04 génère ses propres données en mémoire. Pour tester puis régénérer les données, exécutez les commandes suivantes.

```bash
python -m unittest discover -s tests -v
python forecast.py
```

La graine 2026 sert à recréer `data/weekly.csv` et `data/replay.js`. Le navigateur utilise le boosting de gradient à chaque horizon. Les notebooks sélectionnent un modèle par horizon sur les données de validation. Les versions des bibliothèques peuvent modifier légèrement les résultats. Voir l’[environnement de référence](requirements-reference.txt).
