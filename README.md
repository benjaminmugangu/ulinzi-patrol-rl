# ULINZI — Plateforme d'Optimisation des Patrouilles de Sécurité Urbaine par Apprentissage par Renforcement

> **Mémoire de Master 2 en Génie Informatique**  
> **Auteur** : MUGANGU MUGISHO Benjamin (`@benjaminmugangu`)  
> **Institution** : Université Libre des Pays des Grands Lacs (ULPGL) — Goma, RDC  
> **Directeur** : Prof. BARAKA MUSHAGE Olivier | **Encadreur** : Dr. Abed Wa MUHINDO  
> **Année académique** : 2025–2026

---

## 🎯 Objectif du projet

**Ulinzi** (*sécurité* en swahili) vise à concevoir, modéliser, évaluer expérimentalement et matérialiser sous forme de plateforme web un système d'aide à la décision pour le routage dynamique de patrouilles motorisées en milieu urbain (cas de la ville de **Goma**).

Le projet poursuit **deux axes complémentaires** :
1. **Réalisation logicielle (Plateforme)** : Couplage d'un simulateur microscopique de trafic (**SUMO** sur carte réelle OpenStreetMap de Goma), d'un moteur décisionnel **RL** (Python / Gymnasium), d'un backend **FastAPI + PostgreSQL** et d'une interface cartographique interactive **Next.js + Leaflet**.
2. **Contribution scientifique** : Formulation du problème comme un **Semi-MDP événementiel aux intersections avec masquage d'actions (`MaskablePPO`)**, fonction de récompense sans biais (*Potential-Based Reward Shaping*) arbitrant dissuasion, réactivité aux alertes et **imprévisibilité stratégique** (entropie), et évaluation de la **robustesse *Sim-to-Real*** sous rareté de données et perturbations de trafic (*Domain Randomization*).

> ⚠️ **Statut actuel** : Phase de **Semaine 1 (Cadrage & Structuration)**. Aucun entraînement ni résultat expérimental n'a encore été produit.

---

## 📁 Structure du dépôt

```text
MEMOIRE_MASTER2/
├── .github/ISSUE_TEMPLATE/    # Modèles de tickets GitHub (Recherche & Développement)
├── doc/
│   ├── management/            # Roadmap 60 jours, proposition encadreur, issues, décisions, CR
│   ├── research/              # Revue de littérature, gaps, méthodologie, protocole expérimental
│   └── memoire/               # Rédaction LaTeX du manuscrit et ressources (ULPGL.png)
├── sumo/                      # Carte OSM de Goma, réseau SUMO, trafic et scénarios de risque
├── rl_engine/                 # Environnement Gymnasium Semi-MDP, baselines, entraînement, évaluation
├── backend/                   # API REST / WebSockets (FastAPI + SQLAlchemy + PostgreSQL)
├── frontend/                  # Interface de supervision cartographique (Next.js + Leaflet)
└── tests/                     # Tests unitaires (anti-reward-hacking, connectivité) et intégration
```

---

## 📚 Documentation principale

- [Vue d'ensemble du projet](doc/research/PROJECT_OVERVIEW.md)
- [Objectifs et questions de recherche](doc/research/RESEARCH_OBJECTIVES.md)
- [Feuille de route sur 60 jours (8 semaines)](doc/management/ROADMAP.md)
- [Plan détaillé des tickets GitHub](doc/management/GITHUB_ISSUES_PLAN.md)
- [Proposition de suivi pour l'encadreur](doc/management/SUPERVISOR_PROPOSAL.md)
- [Journal des décisions](doc/management/DECISION_LOG.md)

---

## 🛠️ Environnement matériel et logiciel cible

- **Poste de développement** : Intel Core i5-8350U (4 cœurs / 8 threads, sans GPU dédié).
- **Pile technique prévue** : Python 3.11, SUMO 1.18.0 (`libsumo` / TraCI), Gymnasium, Stable-Baselines3 / `sb3-contrib`, FastAPI, PostgreSQL, Next.js + Leaflet.
