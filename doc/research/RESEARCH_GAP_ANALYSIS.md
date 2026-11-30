# Analyse des Lacunes Scientifiques (Research Gap Analysis)

> **Statut** : Hypothèses de lacunes issues de la Passe 1 (à consolider et vérifier rigoureusement en Semaine 2–3 via `S3-R1`).

---

## 1. Lacunes identifiées dans la littérature existante

### Lacune 1 — Fossé entre routage sur graphe abstrait et trafic microscopique réel
- **Constat** : Les travaux récents sur la patrouille par RL (`Palma-Borda et al., 2025`, `Majumdar et al., 2025`, `Roy & Srivastava`) opèrent sur des graphes abstraits à temps de trajet fixes ou sur des grilles, tandis que les travaux DPRP (`Joe et al., 2022`, `Repasky et al., 2024`) raisonnent au niveau macroscopique des secteurs.
- **Intérêt scientifique** : Dans une ville comme Goma, les temps de parcours réels entre deux *hot spots* dépendent fortement de la topologie orientée (sens uniques, intersections irrégulières) et de la congestion locale. Une politique apprise avec temps statiques peut devenir sous-optimale ou invalide dès qu'on l'exécute dans un trafic stochastique réaliste.

### Lacune 2 — Absence d'intégration conjointe « Navigation microscopique + Bi-objectif Proactif/Réactif + Imprévisibilité mesurée »
- **Constat** : Les approches axées couverture (`Palma-Borda et al., 2025`) ne traitent pas l'interruption par des alertes dynamiques ; les approches DPRP (`Joe et al., 2022`, `Repasky et al., 2024`) ne mesurent pas l'imprévisibilité de la trajectoire routière ; et les évaluations RL naïves à politique déterministe rendent les patrouilles prévisibles.
- **Intérêt scientifique** : Un agent doit arbitrer à chaque intersection entre maintenir une couverture fraîche et **imprévisible** (mesurable par l'entropie des transitions/visites) des *hot spots* et basculer immédiatement vers une alerte urgente sans tomber dans le *reward hacking*.

### Lacune 3 — Dépendance aux archives criminelles massives et vulnérabilité hors distribution (*Global South Data Scarcity*)
- **Constat** : Les modèles récents calibrent leurs graphes sur plusieurs années de logs criminels géolocalisés (Washington D.C., Seattle, Málaga, Atlanta). Dans de nombreux contextes d'Afrique centrale, ces données historiques structurées sont rares, incomplètes ou non numérisées, et le réseau subit des perturbations fréquentes.
- **Intérêt scientifique** : Il est scientifiquement pertinent d'étudier comment entraîner une politique robuste par **Domain Randomization** (sur la demande de trafic, les fermetures d'axes et la dérive spatio-temporelle des poids de risque) et d'évaluer sa résilience face à des scénarios *Out-of-Distribution* non vus à l'entraînement.

### Lacune 4 — Difficulté d'apprentissage des agents RL sur grands graphes routiers à pas fixe (Verrou algorithmique)
- **Constat** : Formuler un MDP routier avec espace d'actions global sur toutes les arêtes à pas de 1 seconde entraîne une explosion combinatoire, des oscillations de cible et une sensibilité extrême au *reward shaping*.
- **Intérêt scientifique** : Une formulation **Semi-MDP événementielle aux intersections avec masquage d'actions (`MaskablePPO`)** et *Potential-Based Reward Shaping* (PBRS) résout ce verrou tout en restant exécutable sur ressources CPU modestes.

---

## 2. À vérifier en Semaine 2–3
- Confirmer qu'aucune publication récente (IEEE/ACM/Springer/ScienceDirect/arXiv) ne combine déjà exactement ces 4 propriétés sur SUMO.
- Formaliser comment chaque lacune se traduit en critère quantitatif testable dans `EXPERIMENTS.md`.
