# Checkpoint C

## Étudiant

- Nom : Raphaël Lauret
- GitHub : Raphaellau26

## Contribution

- TD09 : section Market instruments, inspection de la série AAPL US Equity,
  vérification contre `bloomberg_reference_expected.json` et TD10 handoff
  dans `docs/BLOOMBERG_FIELD_MAPPING.md`
  - Branche : docs/bloomberg-mapping
  - Commit : 9af961b
  - Pull Request : #9
- TD10 : review de la Pull Request #10 (provider Bloomberg)
- TD11 : dashboard Dash `src/dashboard.py`, ajout de dash et plotly
  dans `requirements.txt`
  - Branche : feature/dash-dashboard
  - Commit : 034cbb8
  - Pull Request : #12 (review : VirgileR94)
- TD12 : vérification de `requirements.txt` et test de reproductibilité
  - Branche : feature/release-and-evidence

## Travail réalisé

Documentation du mapping Bloomberg en mode APPROVED_SAMPLE, puis dashboard
Dash qui affiche le snapshot calculé par `build_market_snapshot()` :
instrument, benchmark, mode du provider, lookback, interval, rendements,
performance relative et graphique base 100.

## Principale difficulté

Le code du notebook 05 ne fonctionnait pas tel quel : l'import
`from src.main` échouait, le badge « CONNECTED » laissait croire à une
connexion Bloomberg LIVE et le bouton de thème se bloquait après le premier
clic. Les trois points ont été corrigés dans la Pull Request #12.

## Mode du provider

Bloomberg stage - APPROVED_SAMPLE. Ce mode n'est pas une preuve de
connexion Bloomberg LIVE.

## Environnement propre (04_reproducible_run.png)

- Windows 11, Python 3.12.10
- Nouveau dossier, clone neuf du dépôt (main au commit fd0a769)
- Environnement virtuel vide `.venv`
- `pip install -r requirements.txt` : dash 4.5.2, plotly 7.2.0,
  yfinance 1.8.0

Commandes :

```bash
git clone https://github.com/MehdiMtazi/esilv-marketpulse-g04-t06.git
cd esilv-marketpulse-g04-t06
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe src/main.py
.venv/Scripts/python.exe src/dashboard.py
```

Résultat : `src/main.py` affiche AAPL +6.48 %, SP500 +2.15 % et une
performance relative de +4.33 points ; le dashboard s'ouvre sur
http://127.0.0.1:8050 sans erreur.

## Preuves

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png
