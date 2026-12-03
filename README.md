# donor-data-pipeline

[![tests](https://github.com/wtk-prod/donor-data-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/wtk-prod/donor-data-pipeline/actions/workflows/ci.yml)

Pipeline de données de donateurs fictifs pour le marketing par e-mail : qualité des contacts, consentement, segments et tests A/B dans Odoo.

> **Statut : en construction.** Étape terminée : règles de validité et données fictives.

## Le problème

Une association qui collecte des dons par plusieurs formulaires en ligne accumule des doublons, des données invalides et des consentements éparpillés. Avant d'envoyer une campagne d'e-mails, il faut des contacts fiables et un consentement prouvé.

## Feuille de route

- [x] Mise en place : paquet Python, tests, intégration continue
- [x] Règles de validité et jeu de données fictif
- [ ] Mesure de la qualité des données (DAMA-DMBOK2||ISO)
- [ ] Nettoyage, consentement (RGPD), doublons
- [ ] Segments en SQL
- [ ] Synchronisation avec Odoo et tests A/B des e-mails

## Technologies

Python 3.14, pytest, ruff, GitHub Actions, phonenumbers, Faker. Les autres s'ajoutent à chaque étape.

## Choix techniques

- Structure `src/`, que la documentation de pytest recommande, pour tester le paquet installé.
- Tests et style vérifiés à chaque push par GitHub Actions.
- Historique en Conventional Commits, un commit par changement.
- Colonnes des données fictives reprises des formulaires publics : voir [ADR 1](docs/adr/adr-001.md).

## Lancer le projet

```powershell
git clone https://github.com/wtk-prod/donor-data-pipeline.git
cd donor-data-pipeline
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e . --group dev
pytest
python -m donorpipe.fictif
```

## Auteur

Nzevo Kevin Wete · Licence MIT : voir [LICENSE](LICENSE).

La liste des codes postaux (`reference/codes_postaux_be.csv`) garde sa propre licence, CC BY-NC 4.0 : voir [docs/SOURCES.md](docs/SOURCES.md).
