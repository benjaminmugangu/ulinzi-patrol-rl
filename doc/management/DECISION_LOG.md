# Journal des Décisions (Decision Log)

> Traçabilité des décisions scientifiques, méthodologiques et techniques majeures du projet **ULINZI**.

---

| ID | Date | Décision | Justification scientifique / technique | Alternatives écartées | Statut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D-001** | 2026-11-26 | **Rejet des chiffres et textes de résultats préfabriqués non fondés expérimentalement** | Intégrité scientifique : aucun chiffre ni courbe ne doit précéder les expériences réelles reproductibles. | Conserver des valeurs indicatives sans base expérimentale dans la documentation | Actée |
| **D-002** | 2026-11-26 | **Cadre assumé 100 % simulation contrôlée avec données paramétriques** + suppression des statistiques locales non sourcées | Aucune base criminelle structurée ouverte n'est disponible à Goma ; il faut éviter toute donnée non vérifiable devant le jury. | Utiliser des chiffres non sourcés attribués à des rapports génériques | Actée |
| **D-003** | 2026-11-30 | **Direction scientifique combinée : Piste 1 + Piste 2** (Semi-MDP aux intersections + `MaskablePPO` + PBRS + entropie + *Domain Randomization*) | Résout le passage à l'échelle sur graphe réel, élimine le *reward hacking*, répond au besoin d'imprévisibilité et traite la rareté des données. | PPO naïf 1 Hz sans masquage ; MARL complet jugé trop risqué sur 60 jours / i5-8350U | Validée (à soumettre à l'encadreur) |
| **D-004** | 2026-11-30 | **Baselines obligatoires incluant une heuristique gloutonne compétitive** (`priorité × fraîcheur + plus court chemin alerte`) | Battre uniquement le hasard ne prouve pas l'intérêt du RL devant un jury. | Comparaison uniquement contre une marche aléatoire | Actée |
| **D-005** | 2026-11-30 | **Restructuration du dépôt `MEMOIRE_MASTER2`** avec un dossier propre et une organisation claire | Conserve un dépôt unique sans duplication de répertoires, facilitant la lecture par les encadreurs sur GitHub. | Créer un second dossier indépendant | Validée |
| **D-006** | 2026-11-30 | **Découpage des objectifs hebdomadaires en tickets granulaires** (5–6 tickets/semaine, 44 au total) | Favorise l'apprentissage progressif, la traçabilité GitHub et la maîtrise orale de chaque étape. | 2 gros tickets génériques par semaine | Validée |
