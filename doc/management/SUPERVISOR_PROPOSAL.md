# Proposition de Démarche et de Suivi du Mémoire de Master 2

**À l'attention de :**  
- **Prof. BARAKA MUSHAGE Olivier** (Directeur de mémoire)  
- **Dr. Abed Wa MUHINDO** (Encadreur)  

**Présenté par :** MUGANGU MUGISHO Benjamin  
**Mention :** Master 2 en Génie Informatique — ULPGL Goma (Année académique 2025–2026)  
**Objet :** Proposition personnelle d'organisation technique, scientifique et méthodologique sur 8 semaines pour le projet **ULINZI**  
**Dépôt GitHub du projet** : https://github.com/benjaminmugangu/ulinzi-patrol-rl

---

## Préambule

Ce document présente une **proposition personnelle d'organisation et de méthode de travail** que j'ai structurée avant le démarrage effectif des travaux. Elle est entièrement soumise à vos critiques, recommandations, ajustements et, le cas échéant, à votre validation.

---

## 1. Vision du projet : concilier réalisation logicielle et apport scientifique

Mon sujet porte sur l'optimisation des patrouilles de sécurité urbaine à Goma via l'Apprentissage par Renforcement (*Reinforcement Learning*, RL), matérialisée par une plateforme web interactive (**ULINZI**).

Je souhaite éviter deux écueils classiques :
1. Limiter le mémoire à une simple application logicielle utilisant un algorithme RL standard en « boîte noire » comparé uniquement à une patrouille aléatoire.
2. Mener des développements ou rédactions déconnectés d'une véritable démarche expérimentale vérifiable.

Mon objectif est donc de mener **en parallèle deux axes complémentaires** :
- **Axe Réalisation (Ingénierie logicielle)** : Concevoir et développer une plateforme complète couplant une simulation routière microscopique réaliste de Goma (**SUMO** à partir d'**OpenStreetMap**), un moteur décisionnel **RL** (Python / Gymnasium), une API **FastAPI + PostgreSQL** et une interface cartographique **Next.js + Leaflet**.
- **Axe Recherche (Contribution scientifique)** : Formuler et évaluer rigoureusement une contribution adaptée aux contraintes réelles du problème (graphe urbain réel, arbitrage dissuasion/urgence, imprévisibilité des tournées et rareté des données criminelles).

---

## 2. Orientation scientifique initiale soumise à votre appréciation

À l'issue d'une première analyse du problème et d'un repérage préliminaire de la littérature, voici les choix méthodologiques que je propose d'approfondir dès les deux premières semaines.

**1. Cadre de simulation 100 % paramétrique**  
En l'absence de bases de données policières historiques structurées et accessibles pour Goma, toutes les expérimentations reposeront sur une simulation microscopique contrôlée : réseau routier réel issu d'OpenStreetMap, avec des zones à risque (*hot spots*) définis comme paramètres synthétiques ancrés sur des points géographiques réels.

**2. Modèle de décision aux carrefours**  
Plutôt que de faire décider l'agent à chaque seconde de simulation (ce qui génère des milliers de décisions triviales « continuer tout droit »), je propose que l'agent ne prenne des décisions **qu'aux intersections**, là où il a réellement le choix de sa direction. Cela améliore le réalisme du comportement, réduit le bruit d'entraînement et rend les calculs réalisables sur mon poste de travail (Intel Core i5-8350U, 4 cœurs, sans GPU dédié). L'algorithme utilisé est `MaskablePPO` (variante de PPO qui ne propose à l'agent que les routes physiquement accessibles à chaque jonction).

**3. Récompense équilibrée entre dissuasion, réactivité et imprévisibilité**  
La fonction de récompense combine trois composantes :
- **Fraîcheur de visite** : récompense proportionnelle au temps écoulé depuis la dernière patrouille d'une zone à risque, avec un mécanisme empêchant l'agent de stationner indéfiniment sur une même zone pour accumuler des points.
- **Réactivité aux alertes** : guidage progressif vers le lieu d'une alerte active, sans récompenser le sur-place à proximité.
- **Imprévisibilité** : régularisation incitant l'agent à varier ses itinéraires pour éviter des tournées prévisibles et donc contournables.

**4. Robustesse sous incertitude**  
Évaluation de la résilience du modèle face à des scénarios non rencontrés à l'entraînement (variations de densité de trafic, fermetures temporaires d'axes, évolution des zones à risque) et comparaison obligatoire contre une **heuristique gloutonne compétitive** — et pas uniquement contre une patrouille aléatoire.

---

## 3. Organisation proposée sur 60 jours (8 semaines)

Ce calendrier constitue un cadre de progression personnelle que j'adapterai selon vos retours :

| Période | Volet Plateforme & Code | Volet Recherche & Rédaction |
| :--- | :--- | :--- |
| **Semaine 1** | Configuration de l'environnement (Python 3.11, SUMO 1.18), extraction et audit topologique de la carte OSM de Goma. | Cadrage des questions et hypothèses de recherche, formalisation du protocole scientifique. |
| **Semaine 2** | Parseur de graphe NetworkX/SUMO et implémentation des 2 baselines non-RL (aléatoire sur graphe + heuristique gloutonne). | Revue de littérature multi-bases systématique (12–15 articles vérifiés + matrice comparative). |
| **Semaine 3** | Implémentation de l'environnement `UlinziPatrolEnv` (décision aux intersections + masquage) et tests unitaires anti-comportements parasites. | Formalisation des lacunes scientifiques, modélisation mathématique et définition des métriques d'évaluation. |
| **Semaine 4** | Pipeline d'entraînement reproductible + comparaisons `PPO` vs `MaskablePPO` et études d'ablation (récompense, entropie). | Comparaison vs baselines, vérification formelle de nouveauté, rédaction de la méthodologie. |
| **Semaine 5** | Générateurs de perturbations SUMO (robustesse) + Backend FastAPI / PostgreSQL + bridge temps réel. | Expériences de robustesse sur scénarios dégradés. |
| **Semaine 6** | Frontend Next.js + carte Leaflet temps réel, création d'alertes et ajustement dynamique des poids. | Démonstration et analyse de la boucle supervision humaine. |
| **Semaine 7** | Scripts reproductibles de figures/tableaux et consolidation du code. | Campagne statistique finale multi-seeds + rédaction Chapitres 1 à 3. |
| **Semaine 8** | Nettoyage dépôt, documentation d'exécution et vidéo de démonstration. | Rédaction Chapitre 4 (Discussion/Limites), Conclusion, vérification BibTeX et soutenance blanche. |

---

## 4. Organisation du suivi sur GitHub

Pour assurer une transparence totale sur l'avancement, l'ensemble du projet est structuré dans un dépôt GitHub public :

> 🔗 **https://github.com/benjaminmugangu/ulinzi-patrol-rl**

Ce dépôt comprend :
- **Une séparation claire des tâches** via *GitHub Issues*, *Milestones* (1 par semaine) et *Labels* (`type:dev`, `type:research`, `type:experiment`, `type:docs`), avec des tickets suffisamment granulaires pour tracer chaque apprentissage technique et scientifique.
- **Une traçabilité documentaire évolutive** : fiches bibliographiques vérifiées, journal des décisions, protocole expérimental, rapports hebdomadaires.
- **Un accès libre en consultation** : le dépôt est public, aucune invitation n'est nécessaire pour y accéder et suivre l'avancement.

Les documents clés à consulter en priorité :
1. `README.md` — vue d'ensemble du projet (page d'accueil du dépôt)
2. `doc/management/ROADMAP.md` — feuille de route détaillée sur 60 jours
3. `doc/management/GITHUB_ISSUES_PLAN.md` — catalogue des 44 tickets granulaires
4. `doc/research/RESEARCH_OBJECTIVES.md` — questions de recherche et hypothèses
5. `doc/research/SCIENTIFIC_CONTRIBUTION.md` — contribution scientifique envisagée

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
