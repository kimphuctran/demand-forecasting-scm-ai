# Prévoir la demande textile avec l’IA

Kim Phuc Tran · ENSAIT – Université de Lille

[Accueil](../README.md) · [Télécharger le TP](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) · [Protocole et variables](protocol.md)

Une enseigne propose un pull en laine recyclée, noir ou beige, à Lille, Paris, Lyon, Nantes et Strasbourg. Si un magasin a vendu les 50 pulls disponibles, comment savoir si 50 ou 80 clients en voulaient un ? Votre équipe doit préparer quatre prévisions hebdomadaires et préciser ce que le responsable de la planification peut en déduire.

![Exemple de correction d’une prévision à deux semaines et de calcul de la valeur ajoutée à Lille.](simulation-fr.jpg)

*Exemple d’utilisation de l’interface. La semaine cible de cette illustration diffère des trois essais demandés.*

Décompressez l’archive. Ouvrez `index.html` dans un navigateur en laissant le dossier `data` à côté. Sélectionnez **FR**. La simulation fonctionne hors connexion. Pour travailler dans Colab, ouvrez chaque lien et conservez une copie de votre notebook. Téléchargez les fichiers produits avant de quitter la session.

## Séance 1 · De l’information disponible à la prévision

### 1. Choisir les modèles avant le test · 65 min

[Ouvrir le notebook 01](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb)

Chaque date est le lundi qui désigne la semaine entière. La prévision est émise le dimanche soir après clôture. Les remises sont décidées quatre semaines à l’avance. La température réalisée et la capacité effective de la semaine cible restent inconnues à l’origine.

1. Reconstituez les dates des variables pour les horizons 1 à 4. Modifiez la météo et la disponibilité futures à deux dates de coupure. Vérifiez que les entrées admissibles ne changent pas. Ajoutez une variable qui utilise volontairement le futur et montrez que le test la détecte.
2. Comparez les méthodes sur les mêmes observations. Donnez la WAPE des deux meilleures méthodes à chaque horizon et l’écart en points. Figez le choix sur la validation.
3. Mesurez l’apport du calendrier des remises en retirant cette seule information. Séparez les semaines de promotion des autres semaines et comparez les deux périodes de validation. Expliquez pourquoi ce résultat ne donne pas un effet causal du prix.

### 2. Tenir un journal de prévision · 30 min

Choisissez un magasin et une couleur. Gardez cette série pour les trois essais. Respectez les dates ci-dessous pour éviter d’avoir déjà vu le résultat.

| Dernière semaine observée | Horizon | Semaine cible |
|---|---:|---|
| 4 août 2025 | 1 | 11 août 2025 |
| 11 août 2025 | 2 | 25 août 2025 |
| 25 août 2025 | 4 | 22 septembre 2025 |

Observez la prévision du modèle, la référence saisonnière, la remise et l’intervalle. Saisissez votre estimation ou laissez le champ vide pour conserver celle du modèle. Justifiez votre choix avant de valider. Révélez ensuite la demande simulée. Passez à la prochaine origine possible. Exportez le CSV avant de recharger la page.

La valeur ajoutée de la prévision, ou FVA, est l’erreur absolue du modèle moins celle de votre proposition. Une valeur positive mesure le nombre d’unités d’erreur évitées sur les ventes. Recalculez une ligne puis donnez la moyenne des trois essais, y compris les prévisions inchangées. Que faudrait-il observer pour recommander une correction systématique ?

### 3. Identifier la cible · 25 min

[Ouvrir le notebook 02](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/02_censored_demand.ipynb) et traiter A et B.

Exportez les 800 prévisions avant d’y joindre la demande simulée. Pour une même semaine cible, comparez les quatre prévisions successives. Pour une origine fixe, retrouvez les quatre semaines à venir. Quelle série peut-on additionner ? Pour compter les ventes perdues, ne comptez qu’une fois chaque triplet magasin, couleur et semaine cible.

## Séance 2 · Quelle prévision transmettre au planificateur ?

### 4. Mesurer l’effet des ruptures · 30 min

Terminez les parties C et D du notebook 02. Mesurez la MAE et le biais des mêmes prévisions sur les ventes puis sur la demande simulée. Le biais est la prévision moins la réalisation. Distinguez les semaines où la capacité est atteinte. Vérifiez si le classement change. Comparez ensuite les révisions d’un même modèle aux horizons 4 et 1. Distinguez leur apport de celui de votre correction humaine.

### 5. Contrôler les intervalles et les totaux · 90 min

[Ouvrir le notebook 03](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/03_uncertainty.ipynb)

- Vérifiez à la main un rayon d’intervalle. Comparez couverture observée, largeur et effectif par horizon et magasin. Une couverture visée de 80 % doit être contrôlée sur les données de test.
- Le délai est de trois semaines et la revue est hebdomadaire. Calibrez l’intervalle sur les erreurs du cumul des quatre semaines. Comparez-le à la somme des bornes hebdomadaires. Recommencez sur des périodes qui ne se chevauchent pas.
- Comparez le total obtenu par addition et les prévisions locales ajustées au total du réseau. Mesurez la cohérence puis l’erreur à chaque niveau. Une somme exacte peut masquer des erreurs locales.
- Fixez un seuil d’alerte sur la validation. Datez le premier signal observable. Précisez le périmètre à revoir, le responsable et les conditions de reprise.

## Rendu et évaluation

Remettez vos notebooks, les six CSV de `outputs/`, le journal et une [fiche de diffusion](release.md) d’une page avec une figure et un tableau. Indiquez la graine et les versions utilisées. Si une IA générative vous a aidé, documentez une proposition et le test qui a permis de la vérifier.

| Travail évalué | Points |
|---|---:|
| Disponibilité des variables et contrôle d’une fuite temporelle | 4 |
| Validation, choix figé et retrait du calendrier promotionnel | 3 |
| Journal et calcul indépendant de la FVA | 2 |
| Censure, dénominateurs et révisions | 4 |
| Couverture, largeur et cumul | 3 |
| Cohérence et erreur aux deux niveaux | 2 |
| Alerte datée, périmètre et reproductibilité | 2 |

## Extension · Lancement sans historique · 75 min

[Ouvrir le notebook 04](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/04_launch.ipynb). Un troisième coloris, sauge, arrive dans les cinq magasins. À partir d’un catalogue simulé distinct, comparez trois et sept lancements analogues à une forêt aléatoire sur douze lancements passés. Conservez ensemble tous les magasins d’un même lancement. Enregistrez `sage_forecast.csv` avant d’ouvrir les résultats. Comparez l’erreur de volume et l’erreur de profil hebdomadaire.
