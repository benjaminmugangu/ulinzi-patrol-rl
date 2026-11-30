# Vue d'ensemble du projet — ULINZI

## 1. Contexte et problème abordé
La gestion des patrouilles de sécurité urbaine dans des villes à croissance rapide comme **Goma (RDC)** se heurte à une contrainte de ressources limitées face à des risques criminels hétérogènes dans l'espace et le temps. Lorsque les tournées suivent des schémas statiques, répétitifs ou purement aléatoires :
- les zones critiques (*hot spots*) sont insuffisamment ou irrégulièrement couvertes ;
- la régularité des passages rend les patrouilles prévisibles ;
- les délais d'interception d'incidents urgents augmentent lorsque les unités sont mal positionnées ;
- l'absence de supervision numérique limite la traçabilité et l'analyse opérationnelle.

## 2. Périmètre assumé et contraintes réelles
- **Terrain géographique** : Réseau routier réel de Goma extrait d'**OpenStreetMap (OSM)** et simulé de façon microscopique dans **SUMO 1.18.0**.
- **Statut des données criminelles** : En l'absence de bases de données policières publiques et structurées pour Goma, l'étude assume explicitement un cadre **100 % simulation contrôlée avec données de risque paramétriques/synthétiques** et études de sensibilité hors distribution (*Out-of-Distribution*). Aucune statistique locale non sourcée ne sera utilisée.
- **Unité simulée** : Patrouille motorisée mono-véhicule dans le cœur expérimental (la coordination multi-véhicules étant documentée comme perspective ou extension conditionnelle).
- **Contrainte matérielle** : CPU Intel Core i5-8350U (4 cœurs, 8 threads) sans GPU dédié — imposant une modélisation sobre et efficace (Semi-MDP événementiel aux intersections + `libsumo` plutôt qu'une boucle 1 Hz naïve sur toutes les arêtes).

## 3. Articulation entre Plateforme et Contribution Scientifique

| Couche | Rôle dans le mémoire |
| :--- | :--- |
| **Plateforme `Ulinzi`** | Système web full-stack (FastAPI + PostgreSQL + Next.js/Leaflet + Bridge SUMO) |
| **Fonctionnalités** | Carte temps réel de Goma, suivi de la patrouille, injection d'alertes, ajustement dynamique des poids des *hot spots* |
| **Contribution scientifique** | Formulation Semi-MDP + `MaskablePPO` sur graphe SUMO réel, récompense anti-*reward hacking* (PBRS) avec imprévisibilité (entropie), et robustesse par *Domain Randomization* |
| **Expérimentations** | Benchmarks *headless* multi-seeds comparant le modèle proposé à des baselines solides (aléatoire sur graphe, heuristique gloutonne, PPO sans masquage) |
| **Valeur démontrée** | Amélioration mesurable et statistiquement testée de la couverture, du temps de réponse, de l'équité spatiale, de l'entropie et de la résilience aux perturbations |
