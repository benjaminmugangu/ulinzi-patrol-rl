# Journal et Protocole des Expérimentations (EXPERIMENTS.md)

> **Règle absolue** : Aucun chiffre ni aucune courbe ne figurent ici avant exécution réelle et vérification des logs bruts.  
> Toutes les expériences devront être lancées sur plusieurs graines aléatoires (*seeds*) et sauvegardées avec leur configuration exacte.

---

## 1. Métriques d'évaluation (KPIs scientifiques)

| Métrique | Définition opérationnelle | Objectif |
| :--- | :--- | :--- |
| **Couverture pondérée des *hot spots*** | Fréquence et fraîcheur moyenne pondérée par priorité $P_i$ | Maximiser |
| **Temps de réponse aux alertes (moyenne & P95)** | Durée simulée (s / min) entre apparition de l'alerte et interception (< seuil) | Minimiser |
| **Équité spatiale (Fairness)** | Écart-type ou indice d'inégalité des intervalles de revisite entre *hot spots* | Minimiser les zones délaissées |
| **Imprévisibilité stratégique** | Entropie de Shannon des transitions entre *hot spots* / arêtes | Maximiser (sous contrainte d'efficacité) |
| **Distance / Coût opérationnel** | Kilomètres parcourus par heure simulée | Contrôler |
| **Rétention hors distribution (OOD)** | Ratio de performance sous perturbations (trafic élevé, routes coupées, dérive de risque) | Maximiser |

---

## 2. Campagnes expérimentales prévues

### Expérience 1 — Baselines sur réseau SUMO Goma (Semaine 2)
- *À exécuter* : Comparaison `Patrouille Aléatoire sur graphe` vs `Heuristique Gloutonne (priorité × fraîcheur + plus court chemin alerte)` sur 10+ épisodes.

### Expérience 2 — Validation architecture Semi-MDP & Action Masking (Semaine 4)
- *À exécuter* : `PPO naïf (sans masking)` vs `MaskablePPO Semi-MDP` (vitesse d'apprentissage, taux d'actions invalides, récompense, temps CPU sur i5-8350U).

### Expérience 3 — Étude d'ablation récompense & entropie (Semaine 4)
- *À exécuter* : Comparaison avec/sans PBRS, avec/sans période réfractaire, variation du coefficient d'entropie `ent_coef`.

### Expérience 4 — Robustesse *Sim-to-Real* / *Domain Randomization* (Semaine 5)
- *À exécuter* : `MaskablePPO (nominal)` vs `MaskablePPO-DR` vs `Heuristique Gloutonne` sur scénarios de stress non vus.

### Expérience 5 — Benchmark statistique final (Semaine 7)
- *À exécuter* : Campagne multi-seeds (5+ seeds, intervalles de confiance à 95 %, tests non paramétriques).

---

## 3. Résultats enregistrés
*Aucune expérience exécutée pour le moment (Semaine 1 en cours).*
