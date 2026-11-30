# Proposition de Démarche et de Suivi du Mémoire de Master 2

**À l'attention de :**  
- **Prof. BARAKA MUSHAGE Olivier** (Directeur de mémoire)  
- **Dr. Abed Wa MUHINDO** (Encadreur)  

**Présenté par :** MUGANGU MUGISHO Benjamin  
**Mention :** Master 2 en Génie Informatique — ULPGL Goma (Année académique 2025–2026)  
**Objet :** Proposition personnelle d'organisation technique, scientifique et méthodologique sur 8 semaines pour le projet **ULINZI**

---

## Préambule

Ce document présente une **proposition personnelle d'organisation et de méthode de travail** que j'ai structurée avant le démarrage effectif des travaux. Elle est entièrement soumise à vos critiques, recommandations, ajustements et, le cas échéant, à votre validation.

---

## 1. Vision du projet : concilier réalisation logicielle et apport scientifique

Mon sujet porte sur l'optimisation des patrouilles de sécurité urbaine à Goma via l'Apprentissage par Renforcement (*Reinforcement Learning*, RL), matérialisée par une plateforme web interactive (**ULINZI**).

Je souhaite éviter deux écueils classiques :
1. Limiter le mémoire à une simple application logicielle utilisant un algorithme RL standard en « boîte noire » comparé uniquement à une marche aléatoire.
2. Mener des développements ou rédactions déconnectés d'une véritable démarche expérimentale vérifiable.

Mon objectif est donc de mener **en parallèle deux axes complémentaires** :
- **Axe Réalisation (Ingénierie logicielle)** : Concevoir et développer une plateforme complète couplant une simulation routière microscopique réaliste de Goma (**SUMO** à partir d'**OpenStreetMap**), un moteur décisionnel **RL** (Python / Gymnasium), une API **FastAPI + PostgreSQL** et une interface cartographique **Next.js + Leaflet**.
- **Axe Recherche (Contribution scientifique)** : Formuler et évaluer rigoureusement une contribution adaptée aux contraintes réelles du problème (graphe urbain réel, arbitrage dissuasion/urgence, imprévisibilité des tournées et rareté des données criminelles).

---

## 2. Orientation scientifique initiale soumise à votre appréciation

À l'issue d'une première analyse du problème et d'un repérage préliminaire de la littérature, voici les choix méthodologiques que je propose d'approfondir dès les deux premières semaines :

1. **Cadre de données assumé et transparent** : En l'absence de bases de données policières historiques structurées accessibles pour Goma, les expérimentations reposeront sur une **simulation microscopique contrôlée** utilisant le réseau routier réel d'OpenStreetMap avec des scénarios paramétriques de zones à risque (*hot spots*) et des tests de sensibilité.
2. **Modélisation Semi-MDP avec masquage topologique (`MaskablePPO`)** : Plutôt qu'un espace d'actions plat interrogeant toutes les rues de la ville à chaque seconde, je propose de modéliser la patrouille comme un **Semi-MDP événementiel aux intersections**, où l'agent choisit uniquement parmi les arêtes sortantes physiquement accessibles. Ce choix améliore le réalisme topologique et rend l'entraînement réalisable sur mon poste de travail (Intel Core i5-8350U, 4 cœurs, sans GPU dédié).
3. **Arbitrage Dissuasion–Intervention, anti-*reward hacking* et Imprévisibilité** : Conception d'une fonction de récompense combinant fraîcheur de visite (avec période réfractaire), *Potential-Based Reward Shaping* (PBRS) pour la réponse aux alertes, et régularisation d'entropie pour éviter des tournées déterministes prévisibles.
4. **Robustesse sous incertitude (*Domain Randomization*)** : Évaluation de la résilience du modèle face à des scénarios non vus à l'entraînement (variations de trafic, fermetures d'axes, évolution dynamique des poids de risque) et comparaison obligatoire contre une **heuristique gloutonne compétitive** en plus de la patrouille aléatoire.

---

## 3. Organisation proposée sur 60 jours (8 semaines)

Ce calendrier constitue un cadre de progression personnelle que j'adapterai selon vos retours :

| Période | Volet Plateforme & Code | Volet Recherche & Rédaction |
| :--- | :--- | :--- |
| **Semaine 1** | Configuration environnement (Python 3.11, SUMO 1.18), extraction et audit topologique de la carte OSM de Goma. | Cadrage des questions/hypothèses de recherche, nettoyage méthodologique. |
| **Semaine 2** | Parseur de graphe NetworkX/SUMO et implémentation des 2 baselines non-RL (Aléatoire sur graphe + Heuristique gloutonne). | Revue de littérature multi-bases systématique (12–15 articles vérifiés + matrice comparative). |
| **Semaine 3** | Implémentation de l'environnement `UlinziPatrolEnv` (Semi-MDP + masquage) et tests unitaires anti-*reward hacking*. | Formalisation des *Research Gaps*, de la formulation mathématique Semi-MDP et des métriques d'évaluation. |
| **Semaine 4** | Pipeline d'entraînement reproductible + comparaisons `PPO` vs `MaskablePPO` et ablations (PBRS, entropie). | Comparaison vs baselines, vérification formelle de nouveauté, rédaction `METHODOLOGY.md`. |
| **Semaine 5** | Générateurs de perturbations SUMO (*Domain Randomization*) + Backend FastAPI / PostgreSQL + bridge temps réel. | Expériences de robustesse *Out-of-Distribution* (scénarios dégradés). |
| **Semaine 6** | Frontend Next.js + carte Leaflet temps réel, création d'alertes et ajustement dynamique des poids. | Démonstration et analyse de la boucle *Human-in-the-Loop*. |
| **Semaine 7** | Scripts reproductibles de figures/tableaux et consolidation du code. | Campagne statistique finale multi-seeds + rédaction Chapitres 1 à 3. |
| **Semaine 8** | Nettoyage dépôt, documentation d'exécution et vidéo de démonstration. | Rédaction Chapitre 4 (Discussion/Limites), Conclusion, vérification BibTeX et soutenance blanche. |

---

## 4. Organisation du suivi sur GitHub

Pour assurer une transparence totale sur l'avancement, je souhaite structurer l'ensemble du projet dans un dépôt GitHub dédié (`benjaminmugangu/ulinzi-patrol-rl`) comprenant :
- **Une séparation claire des tâches** via *GitHub Issues*, *Milestones* (1 par semaine) et *Labels* (`type:dev`, `type:research`, `type:experiment`, `type:docs`), avec des tickets suffisamment granulaires pour tracer chaque apprentissage technique et scientifique.
- **Une traçabilité documentaire évolutive** : journal de recherche, fiches bibliographiques vérifiées, journal des décisions, protocole expérimental et rapports hebdomadaires.
- **Un accès en consultation/revue** pour vous permettre, si vous le souhaitez, de suivre les jalons, consulter les rapports hebdomadaires et formuler vos remarques directement sur le dépôt.

---

## 5. Proposition de suivi hebdomadaire et de réunions

Si ce format vous convient, je souhaiterais proposer **un point de suivi hebdomadaire court (30 à 45 minutes)** à la fin de chaque semaine, appuyé sur :
1. Un **rapport d'avancement hebdomadaire** envoyé en amont (tâches réalisées/non réalisées, difficultés, avancées scientifiques, décisions et risques).
2. Un **ordre du jour ciblé** avec des questions scientifiques précises sur lesquelles recueillir votre arbitrage.
3. Un **compte rendu synthétique** archivé dans le dépôt après chaque échange.

---

## 6. Livrables attendus au terme des 8 semaines

1. Le **manuscrit complet du mémoire** (LaTeX + PDF) reposant uniquement sur des références vérifiées et des résultats expérimentaux reproductibles.
2. Le **code source complet et testé** (environnement SUMO/RL, baselines, scripts d'expériences, backend FastAPI, frontend Next.js).
3. Une **démonstration fonctionnelle** de la plateforme *Ulinzi* couplée au simulateur SUMO.
4. Le **support de présentation** pour la soutenance.

---

*Je reste pleinement à l'écoute de vos observations pour ajuster cette démarche, son calendrier ou son périmètre scientifique avant d'engager les développements de la Semaine 1.*
