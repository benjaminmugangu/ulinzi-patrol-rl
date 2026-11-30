# Organisation des Réunions de Suivi & Modèles de Rapports

> **Statut** : Ces 8 réunions hebdomadaires constituent une **proposition personnelle** soumise à l'appréciation de Dr. Abed Wa MUHINDO et Prof. BARAKA MUSHAGE Olivier (aucun engagement déjà imposé).

---

## 1. Calendrier proposé des 8 réunions de suivi (30 à 45 min/semaine)

### Réunion 1 (Fin Semaine 1) — Validation du cadrage et de la démarche
- **Objectif** : Présenter la vision du projet, la démarche en 60 jours, l'organisation GitHub et le premier réseau SUMO extrait de Goma.
- **Ordre du jour** : (1) Présentation de la problématique et des objectifs ; (2) Discussion sur la stratégie plateforme + contribution scientifique ; (3) Validation du périmètre cartographique de Goma et du scénario paramétrique ; (4) Avis sur le rythme de suivi et l'accès GitHub.
- **Documents à présenter** : `SUPERVISOR_PROPOSAL.md`, `ROADMAP.md`, `PROJECT_OVERVIEW.md`, capture `sumo-gui` du réseau pilote de Goma.
- **Questions scientifiques** : Le périmètre pilote retenu à Goma est-il représentatif ? Le cadrage *simulation paramétrique* convient-il aux exigences de l'ULPGL ?
- **Décisions à prendre** : Accord sur le plan de travail, fréquence des points, rôle sur GitHub.
- **Prochaines actions** : Démarrer la revue bibliographique multi-bases et implémenter les baselines.

### Réunion 2 (Fin Semaine 2) — État de l'art vérifié et benchmarks des baselines
- **Objectif** : Valider la revue de littérature vérifiée et analyser le comportement des deux baselines (aléatoire et heuristique gloutonne) sur la carte de Goma.
- **Ordre du jour** : (1) Synthèse des articles clés (2022–2025) ; (2) Matrice comparative et premières lacunes ; (3) Résultats des baselines non-RL.
- **Documents à présenter** : `LITERATURE_REVIEW.md`, `REFERENCES.md`, chiffres de benchmark Baseline 1 vs Baseline 2.
- **Questions scientifiques** : La liste des travaux de référence couvre-t-elle les axes attendus ? La baseline gloutonne est-elle suffisamment compétitive pour servir de référence ?
- **Décisions à prendre** : Validation du corpus bibliographique et des métriques d'évaluation.
- **Prochaines actions** : Formaliser le Semi-MDP et les tests anti-*reward hacking*.

### Réunion 3 (Fin Semaine 3) — Validation formelle du Semi-MDP et de la contribution envisagée
- **Objectif** : Faire valider l'équation mathématique du Semi-MDP, la fonction de récompense (PBRS + fraîcheur + entropie) et la formulation des *Research Gaps*.
- **Ordre du jour** : (1) Présentation des lacunes scientifiques ; (2) Architecture du Semi-MDP et masquage d'actions ; (3) Démonstration des tests unitaires contre le *reward hacking*.
- **Documents à présenter** : `RESEARCH_GAP_ANALYSIS.md`, `METHODOLOGY.md` (section MDP), résultats `pytest`.
- **Questions scientifiques** : Les termes de récompense et d'actualisation Semi-MDP ($\gamma^{\Delta t}$) sont-ils rigoureusement justifiés ?
- **Décisions à prendre** : Feu vert sur la formulation avant lancement des campagnes d'entraînement.
- **Prochaines actions** : Lancer les entraînements `MaskablePPO` et ablations en S4.

### Réunion 4 (Fin Semaine 4) — Premiers résultats RL, ablations et vérification de nouveauté
- **Objectif** : Analyser les premières courbes d'apprentissage réelles sur i5-8350U, les études d'ablation et le positionnement de nouveauté.
- **Ordre du jour** : (1) `PPO naïf` vs `MaskablePPO` ; (2) Effet du PBRS et de l'entropie ; (3) Comparaison initiale vs Heuristique gloutonne ; (4) Vérification de nouveauté.
- **Documents à présenter** : Courbes d'apprentissage réelles, `SCIENTIFIC_CONTRIBUTION.md`, `EXPERIMENTS.md` (Exp. 2–3).
- **Questions scientifiques** : La contribution candidate apporte-t-elle un gain mesurable ou un compromis défendable face à l'heuristique gloutonne ?
- **Décisions à prendre** : Verrouillage définitif de la contribution scientifique et ajustement éventuel des hyperparamètres.
- **Prochaines actions** : Implémenter le protocole *Domain Randomization* et démarrer le backend.

### Réunion 5 (Fin Semaine 5) — Robustesse *Out-of-Distribution* et Backend API
- **Objectif** : Évaluer la résilience du modèle face aux perturbations (trafic, routes fermées, dérive des *hot spots*) et valider l'API FastAPI/PostgreSQL.
- **Ordre du jour** : (1) Résultats des stress-tests OOD ; (2) Architecture base de données et API REST/WebSocket.
- **Documents à présenter** : `EXPERIMENTS.md` (Exp. 4), schéma SQLAlchemy, démo Swagger `/docs`.
- **Questions scientifiques** : Les scénarios de perturbation reflètent-ils de manière crédible les aléas urbains de Goma ?
- **Décisions à prendre** : Validation des résultats de robustesse et gel du contrat API pour le frontend.
- **Prochaines actions** : Développer le dashboard Next.js + Leaflet et tester la boucle complète.

### Réunion 6 (Fin Semaine 6) — Démonstration de la plateforme intégrée (*Human-in-the-Loop*)
- **Objectif** : Démontrer la plateforme web complète pilotant en temps réel l'agent RL dans SUMO.
- **Ordre du jour** : (1) Démo live carte Leaflet + injection d'alertes + pondération dynamique ; (2) Vérification des tests d'intégration ; (3) Planification de la campagne statistique finale.
- **Documents à présenter** : Application locale en fonctionnement, trace d'adaptation *Human-in-the-Loop*.
- **Questions scientifiques** : Comment valoriser la boucle *Human-in-the-Loop* dans la partie expérimentale du mémoire ?
- **Décisions à prendre** : Gel des fonctionnalités logicielles avant la phase finale d'expériences et rédaction.
- **Prochaines actions** : Lancer les runs multi-seeds (5+ seeds) et entamer la rédaction des Chapitres 1–3.

### Réunion 7 (Fin Semaine 7) — Audit des résultats statistiques et relecture Chapitres 1–3
- **Objectif** : Valider les tableaux statistiques finaux et examiner l'avancement de la rédaction scientifique.
- **Ordre du jour** : (1) Résultats finaux avec intervalles de confiance et tests statistiques ; (2) Analyse des cas d'échec ; (3) Relecture du plan et des Chapitres 1–3.
- **Documents à présenter** : `EXPERIMENTS.md` finalisé, brouillon LaTeX Chapitres 1–3.
- **Questions scientifiques** : Les conclusions tirées des tests statistiques sont-elles proportionnées et rigoureuses ?
- **Décisions à prendre** : Corrections demandées sur la rédaction avant écriture de la discussion finale.
- **Prochaines actions** : Rédiger Chapitre 4 (Discussion/Limites), Conclusion et préparer la soutenance.

### Réunion 8 (Fin Semaine 8) — Relecture générale et pré-soutenance blanche
- **Objectif** : Valider le manuscrit complet, la reproductibilité du dépôt GitHub et le support de soutenance orale.
- **Ordre du jour** : (1) Revue du mémoire complet ; (2) Vérification du dépôt GitHub et vidéo démo ; (3) Simulation orale (20 min + questions).
- **Documents à présenter** : Manuscrit PDF complet, diaporama, vidéo démo, `README.md`.
- **Questions scientifiques** : Quels points du mémoire risquent le plus d'être attaqués par le jury ?
- **Décisions à prendre** : Autorisation de dépôt / ajustements finaux.
- **Prochaines actions** : Dépôt final du mémoire.

---

## 2. Modèle de Compte Rendu de Réunion (à dupliquer après chaque rencontre)

```markdown
# Compte Rendu — Réunion [R#]
- **Date & Heure** : AAAA-MM-JJ | HH:MM – HH:MM
- **Participants** : MUGANGU MUGISHO Benjamin, Dr. Abed Wa MUHINDO, [Prof. BARAKA MUSHAGE Olivier]
- **Tickets / Jalons examinés** : ...

## 1. Points présentés
- ...

## 2. Remarques, critiques et recommandations de l'encadreur
- ...

## 3. Décisions actées (à reporter dans DECISION_LOG.md)
- ...

## 4. Actions retenues avant la prochaine réunion
| Action | Responsable | Échéance | Ticket lié |
| :--- | :--- | :--- | :--- |
| ... | Moi | ... | ... |
```

---

## 3. Modèle de Rapport d'Avancement Hebdomadaire (Fin de semaine)

```markdown
# Rapport Hebdomadaire — Semaine [S#] (Du JJ/MM au JJ/MM/AAAA)

- **Objectifs de la semaine** : ...
- **Tâches prévues** : (Liste des IDs de tickets)
- **Tâches réalisées** : ...
- **Tâches non réalisées (et cause)** : ...
- **Difficultés rencontrées** : ...
- **Décisions techniques prises** : ...
- **Avancées scientifiques** : ...
- **Nouvelles références vérifiées** : ...
- **Hypothèses formulées / révisées** : ...
- **Résultats factuels obtenus (sans extrapolation)** : ...
- **Risques identifiés** : ...
- **Plan de la semaine suivante** : ...
```
