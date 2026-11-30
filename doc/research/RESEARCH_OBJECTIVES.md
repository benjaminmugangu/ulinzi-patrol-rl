# Objectifs, Questions et Hypothèses de Recherche

> **Note de rigueur** : Ce document distingue strictement les **questions et hypothèses de travail** (à tester) des **résultats** (qui restent tous à produire).

---

## 1. Question centrale de recherche
**Comment modéliser et entraîner une politique d'Apprentissage par Renforcement capable de naviguer sur un réseau routier urbain réel microscopique (cas de Goma) pour optimiser conjointement la couverture dissuasive imprévisible des zones à risque et la réactivité aux alertes d'urgence, tout en restant robuste face à la rareté des données et aux perturbations du trafic ?**

## 2. Sous-questions de recherche
1. **RQ1 (Formulation & Passage à l'échelle)** : Dans quelle mesure une formulation **Semi-MDP événementielle aux intersections avec masquage d'actions (`MaskablePPO`)** améliore-t-elle la convergence et la qualité de routage par rapport à une formulation à pas fixe sans masquage sur un graphe urbain réel sous SUMO ?
2. **RQ2 (Bi-objectif & Imprévisibilité)** : Comment concevoir une fonction de récompense immunisée contre le *reward hacking* (*Potential-Based Reward Shaping* + fraîcheur bornée + régularisation d'entropie) permettant de surpasser une **heuristique gloutonne intelligente** (`priorité × fraîcheur + déviation d'alerte`) sur le compromis couverture / temps de réponse / imprévisibilité ?
3. **RQ3 (Robustesse *Sim-to-Real* / Rareté de données)** : Dans quelle mesure l'entraînement par **Domain Randomization** (variation de densité de trafic, fermetures partielles d'axes, dérive temporelle des *hot spots*) réduit-il la dégradation de performance en scénarios hors distribution (*Out-of-Distribution*) ?
4. **RQ4 (Intégration opérationnelle)** : Comment intégrer le moteur décisionnel entraîné dans une architecture web interactive (*FastAPI / PostgreSQL / Next.js*) permettant une supervision temps réel et une réactivité immédiate à des alertes ou repondérations humaines (*Human-in-the-Loop*) ?

## 3. Hypothèses de travail (à confirmer ou infirmer expérimentalement)
- **H1** : Un Semi-MDP aux intersections avec masquage topologique réduit significativement la variance et accélère la convergence par rapport à un espace d'actions global non masqué.
- **H2** : Une récompense basée sur le potentiel (PBRS) pour l'interception et sur la fraîcheur bornée pour la couverture élimine les comportements dégénérés (stationnement sur un *hot spot* ou blocage avant le seuil d'alerte).
- **H3** : L'agent `MaskablePPO` entraîné dépasse à la fois la patrouille aléatoire sur graphe et l'heuristique gloutonne sur un compromis multi-critères incluant le temps de réponse moyen, la couverture pondérée, l'équité spatiale et l'entropie de trajectoire.
- **H4** : Un agent entraîné avec *Domain Randomization* conserve une performance supérieure à un agent entraîné sur scénario nominal fixe lorsque la congestion, les fermetures de routes ou la distribution spatiale des risques varient.

## 4. Objectifs opérationnels et scientifiques
- **O1** : Construire un environnement de simulation reproductible basé sur OpenStreetMap Goma et SUMO 1.18.0 (`libsumo`).
- **O2** : Implémenter des baselines non-RL crédibles (Aléatoire sur graphe + Heuristique gloutonne + optionnellement patrouille cyclique) afin d'éviter toute comparaison biaisée.
- **O3** : Formaliser, implémenter et auditer le Semi-MDP (`UlinziPatrolEnv`), le masquage d'actions et les tests unitaires anti-*reward hacking*.
- **O4** : Conduire des campagnes expérimentales multi-seeds, des études d'ablation et des tests de stress hors distribution.
- **O5** : Développer la plateforme web *Ulinzi* connectée en temps réel au moteur RL/SUMO pour la démonstration et la validation *Human-in-the-Loop*.
