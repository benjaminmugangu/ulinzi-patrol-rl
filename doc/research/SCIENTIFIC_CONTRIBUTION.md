# Contribution Scientifique Envisagée

> **Statut** : Direction validée le 2026-11-30 (**Piste 1 + Piste 2**).  
> **Niveau d'originalité provisoire** : *Adaptation méthodologique rigoureuse et amélioration ciblée* — la nouveauté exacte sera vérifiée et classifiée formellement en **Semaine 4 (`S4-R2`)** après revue de littérature complète.

---

## 1. Énoncé synthétique de la contribution candidate

Ce travail propose un cadre de **planification adaptative de patrouilles urbaines sur graphe routier microscopique réel**, combinant :
1. **Un Semi-MDP événementiel aux intersections avec masquage topologique (`MaskablePPO`)** exécuté sous SUMO (`libsumo`), où l'agent ne prend des décisions qu'aux jonctions ou à l'achèvement d'arêtes et ne choisit que parmi les arêtes sortantes physiquement accessibles.
2. **Une fonction de récompense bi-objectif théoriquement bornée et immunisée contre le *reward hacking*** :
   - composante dissuasive basée sur la **fraîcheur de visite** (avec période réfractaire réelle pour interdire le stationnement sur un *hot spot*) ;
   - composante réactive utilisant le **Potential-Based Reward Shaping (PBRS)** pour l'interception d'alertes (guidage continu sans récompenser le sur-place) ;
   - régularisation / bonus d'**imprévisibilité contrôlée** (entropie de la politique / diversité des séquences de visite).
3. **Un protocole d'entraînement robuste par *Domain Randomization*** (variation stochastique du trafic ambiant, fermetures aléatoires d'axes, dérive dynamique des poids de risque) pour garantir la résilience en contexte de **rareté de données** (scénario paramétrique de Goma), couplé à une **plateforme web *Human-in-the-Loop*** permettant la supervision et l'adaptation dynamique en temps réel.

---

## 2. Grille d'évaluation de la contribution (à finaliser en Semaine 4)

| Dimension | Détail provisoire | À verrouiller en |
| :--- | :--- | :--- |
| **Travaux les plus proches** | `Palma-Borda et al. (2025)`, `Majumdar et al. (2025)`, `Joe et al. (2022)`, `Repasky et al. (2024)` | S2 (`S2-R2`) |
| **Différence mesurable** | Navigation microscopique OSM/SUMO + Semi-MDP masqué + bi-objectif avec entropie + tests OOD | S4 (`S4-R2`) |
| **Baselines obligatoires** | (1) Patrouille aléatoire valide sur graphe, (2) Heuristique gloutonne `priorité × fraîcheur + plus court chemin alerte`, (3) PPO standard sans masking/PBRS | S2–S4 |
| **Critères de validation** | Couverture pondérée des *hot spots*, temps de réponse moyen & P95 aux alertes, équité spatiale (index de Gini/variance de couverture), entropie de trajectoire, score de rétention OOD | S3 (`S3-R3`) |
| **Risques principaux** | (a) L'heuristique gloutonne peut être très difficile à battre sur petit réseau ; (b) Temps CPU sur i5-8350U si la zone OSM est trop vaste | S1–S4 |
