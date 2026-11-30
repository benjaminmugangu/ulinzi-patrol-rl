# Revue de Littérature (État d'avancement : Semaine 1 — Passe préliminaire)

> **Statut** : Base initialisée après la Passe 1 du 26/11/2026.  
> **À compléter en Semaine 2** (tickets `S2-R1`, `S2-R2`, `S2-R3`) via une recherche systématique documentée sur Google Scholar, IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect, arXiv et Semantic Scholar.

---

## 1. Taxonomie du domaine
- **Domaine scientifique principal** : Intelligence Artificielle appliquée aux Systèmes Urbains Intelligents (*Smart Urban Mobility & Public Safety*), à l'intersection entre **Apprentissage par Renforcement Profond (DRL)**, **Recherche Opérationnelle (VRP dynamique / DPRP)** et **Théorie des Jeux de Sécurité**.
- **Sous-domaines pertinents** :
  1. Routage et planification de patrouilles sur graphes routiers (*Patrol Routing*).
  2. Dispatching dynamique bi-objectif proactif/réactif (*DPRP*).
  3. Jeux de sécurité de Stackelberg et politiques imprévisibles (*Entropy / Randomization*).
  4. Simulation microscopique de trafic (SUMO) et robustesse *Sim-to-Real* (*Domain Randomization*).

## 2. Protocole de recherche documentaire (à journaliser)

| Passe | Date | Bases interrogées | Mots-clés principaux | Limites connues |
| :--- | :--- | :--- | :--- | :--- |
| **Passe 1** | 2026-11-26 | Indexation web (arXiv, MDPI, AAAI/ICAPS, Semantic Scholar) | `"police patrol" "reinforcement learning" routing dispatching`, `"Cooperative Patrol Routing"`, `"unpredictability" "entropy" "patrol"`, `"graph neural network" "action masking" patrol` | Requête stricte `sciencedirect.com`/`link.springer.com` sans résultat direct ; erreur HTTP 503 sur requête « Kieu ». À compléter en S2. |
| **Passe 2** | *Prévue S2* | Google Scholar, IEEE Xplore, ACM DL, SpringerLink, ScienceDirect, arXiv | *À documenter lors de `S2-R1`* | *À documenter* |

## 3. Fiches analytiques des premiers travaux vérifiés

### [1] Palma-Borda, Guzmán & Belmonte (2025) — `arXiv:2501.08020`
- **Problème** : Planifier des itinéraires de patrouille urbaine coordonnés et imprévisibles pour maximiser la couverture des zones criminogènes.
- **Méthodologie** : Modélisation sous forme de Dec-POMDP sur graphe non orienté extrait de Málaga (cellules de ~50 m) ; comparaison de méthodes MARL avec **VDPPO** comme meilleur algorithme ; métrique de couverture inspirée du *Predictive Accuracy Index* (PAI).
- **Résultats rapportés** : Couverture > 90 % des 3 % nœuds les plus criminogènes (et 65 % du top 20 %) sur les scénarios évalués.
- **Limites** : Temps de trajet statiques sur graphe abstrait ; absence de simulateur de trafic microscopique (feux, congestion) ; pas de gestion d'alertes d'urgence dynamiques en temps réel ; dépendance à des données criminelles historiques détaillées.

### [2] Majumdar, Awasthi & Szolga (2025) — DOI `10.3390/app15158565`
- **Problème** : Planification de patrouilles tenant compte du risque spatio-temporel évolutif et de contraintes capteurs/énergie.
- **Méthodologie** : Graphe spatio-temporel alimenté par des données réelles (Washington D.C., Seattle) ; benchmark **DQN vs DDQN vs PPO** avec télémétrie synthétique de véhicule.
- **Résultats rapportés** : DDQN converge plus vite et obtient un meilleur score cumulé sur graphe discret, tandis que PPO montre une meilleure adaptabilité en présence de bruit capteur élevé.
- **Limites** : Nécessite des séries historiques criminelles volumineuses ; n'intègre pas la physique microscopique du trafic urbain (type SUMO) en boucle fermée ni la gestion d'alertes citoyennes temps réel.

### [3] Joe, Lau & Pan (2022) — DOI `10.1609/icaps.v32i1.19831`
- **Problème** : Arbitrage dynamique bi-objectif entre patrouille préventive (présence) et intervention réactive sur incidents imprévus (*DPRP*).
- **Méthodologie** : Apprentissage par différence temporelle (TD-learning avec *experience replay*) couplé à une heuristique de replanification par *ejection chains*.
- **Limites** : Représentation macroscopique par secteurs (*beats*), sans routage tour-par-tour sur graphe routier réel ni mesure d'imprévisibilité de trajectoire.

### [4] Repasky, Wang & Xie (2024) — `arXiv:2409.02246`
- **Problème** : Optimisation conjointe du routage de patrouille et du dispatch d'urgence (souvent traités séparément).
- **Méthodologie** : MARL hétérogène (Q-learners indépendants avec DQN partagé) + Programmation Linéaire Mixte (MIP) pour la combinatoire de dispatch, testé sur données d'Atlanta.
- **Limites** : Biais observé en faveur des incidents rapides au détriment des incidents longs ; coût combinatoire ; abstraction macro sans simulation microscopique de trafic.

### [5] Brown, Saisubramanian, Varakantham & Tambe — *STREETS* (AAAI)
- **Problème** : Dissuasion des infractions routières sous temps de trajet incertains et ressources limitées.
- **Méthodologie** : Jeu de sécurité de Stackelberg + MDP modélisant l'arbitrage exploration (imprévisibilité) / exploitation (points chauds).
- **Limites** : Pas d'apprentissage profond de routage tour-par-tour sous simulateur microscopique ni de couplage à une plateforme d'alertes dynamiques en temps réel.

### [6] Roy & Srivastava — *Decentralized RL for Multi-Agent Patrol Routing* (AAMAS)
- **Problème** : Positionnement et routage d'unités d'intervention d'urgence selon la distribution géographique des appels et les contraintes de carburant/trajet.
- **Limites** : Discrétisation en grille urbaine ne reflétant ni la géométrie réelle des sens uniques ni les goulots de circulation.

---

## 4. Sections à compléter en Semaine 2 (`S2-R2` & `S2-R3`)
- [ ] Compléter les métadonnées exactes (années/DOI manquants) de `Brown et al.`, `Roy & Srivastava`, `Wong et al.`, `Bazán Guillén et al.`.
- [ ] Ajouter 6 à 9 articles supplémentaires (incluant `MaskablePPO` / Huang & Ontañón, `PBRS` / Ng et al., travaux SUMO+RL en routage de véhicules d'urgence/patrouille, *Domain Randomization* en mobilité).
- [ ] Produire la matrice comparative complète par axes scientifiques.
