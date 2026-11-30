# Feuille de Route Personnelle sur 60 Jours (8 Semaines) — Projet ULINZI

> **Statut** : Proposition personnelle d'organisation (avant présentation et validation par Dr. Abed Wa MUHINDO et Prof. BARAKA MUSHAGE Olivier).  
> **Principe directeur** : Mener de front la réalisation technique (**Mission A**) et la recherche scientifique (**Mission B**) par **tickets granulaires et pédagogiques**, en priorisant la solidité scientifique et la compréhension réelle sur l'effet vitrine.

---

## Vue d'ensemble des priorités sur 60 jours

- **Priorité P0 (Non négociable)** : Carte SUMO Goma connexe + Baselines solides + Environnement Semi-MDP (`MaskablePPO`, anti-*reward hacking*) + Ablations & Robustesse OOD + Rédaction rigoureuse du mémoire.
- **Priorité P1 (Cœur démonstrateur)** : Backend FastAPI + PostgreSQL + Frontend Next.js/Leaflet connecté en temps réel au moteur RL/SUMO.
- **Priorité P2 (Bonus uniquement si S1–S6 en avance)** : Expérience exploratoire à 2 véhicules (MARL) ou déploiement conteneurisé avancé.

---

## Semaine 1 : Cadrage, Environnement & Carte SUMO de Goma (`M1`)
- **Objectifs** : Verrouiller l'organisation GitHub et l'environnement Python 3.11 + SUMO 1.18.0 ; extraire et auditer le réseau routier réel de Goma ; préparer le dossier de suivi pour l'encadreur.
- **Activités de développement** :
  - `S1-D1` : Initier Git, créer `.venv` sur Python 3.11, tester `libsumo` / `traci` et l'accès PostgreSQL.
  - `S1-D2` : Extraire la zone pilote de Goma depuis OpenStreetMap (ex. Himbi – Centre – Volcan) et convertir avec `netconvert`.
  - `S1-D3` : Auditer la topologie du graphe SUMO (composante fortement connexe, nœuds isolés, vitesses, sens uniques) et visualiser sous `sumo-gui`.
  - `S1-D4` : Générer le trafic ambiant (`randomTrips.py` + `duarouter`) et formaliser `sumo/hotspots.json` paramétrique.
- **Activités scientifiques** :
  - `S1-R1` : Maîtriser les fondements MDP/Semi-MDP et verrouiller `RESEARCH_OBJECTIVES.md`.
  - `S1-M1` : Finaliser `SUPERVISOR_PROPOSAL.md` et préparer la Réunion 1.
- **Livrables** : Dépôt structuré, `.venv` fonctionnel, `sumo/goma.net.xml` connexe vérifié, `sumo/hotspots.json`, dossier encadreur.
- **Critères d'acceptation** : Une simulation SUMO tourne sans erreur avec trafic ambiant ; un script vérifie la connexité du graphe ; être en mesure d'expliquer le problème, RQ1–RQ4 et le choix du Semi-MDP.
- **Dépendances** : Accès à Python 3.11 et SUMO 1.18.0.
- **Risques** : Carte OSM de Goma trop vaste ou comportant des culs-de-sac non connexes → *Mitigation* : sélectionner un périmètre urbain représentatif puis extraire sa plus grande composante fortement connexe.

---

## Semaine 2 : État de l'Art Vérifié & Baselines de Référence (`M2`)
- **Objectifs** : Conduire une revue de littérature multi-bases 100 % vérifiable et construire les baselines non-RL indispensables à toute évaluation honnête.
- **Activités de développement** :
  - `S2-D1` : Construire le parseur de graphe routier SUMO (NetworkX : arêtes, distances, temps de parcours estimés).
  - `S2-D2` : Implémenter la **Baseline 1** (Patrouille aléatoire valide respectant la topologie routière).
  - `S2-D3` : Implémenter la **Baseline 2** (Heuristique gloutonne `priorité × fraîcheur` + plus court chemin vers l'alerte) et lancer le premier benchmark comparatif.
- **Activités scientifiques** :
  - `S2-R1` : Recherche systématique documentée (Google Scholar, IEEE, ACM, Springer, ScienceDirect, arXiv, Semantic Scholar).
  - `S2-R2` : Rédiger 12 à 15 fiches de lecture critiques (problème, méthode, résultats, limites).
  - `S2-R3` : Consolider `LITERATURE_REVIEW.md` et `REFERENCES.md`.
- **Livrables** : `LITERATURE_REVIEW.md`, `REFERENCES.md`, `rl_engine/baselines.py`, premiers logs comparatifs Baseline 1 vs Baseline 2.
- **Critères d'acceptation** : Aucune référence non vérifiée ; les deux baselines tournent sur au moins 10 épisodes reproductibles.
- **Dépendances** : `S1-D3`, `S1-D4`.
- **Risques** : Accès payant sur certains éditeurs (IEEE/ScienceDirect) → *Mitigation* : croiser résumés éditeurs, arXiv, Semantic Scholar et dépôts ouverts.

---

## Semaine 3 : Lacunes Scientifiques & Conception du Semi-MDP (`M3`)
- **Objectifs** : Formaliser mathématiquement les *Research Gaps*, le Semi-MDP événementiel et la fonction de récompense anti-*reward hacking*, puis implémenter et tester unitairement `UlinziPatrolEnv`.
- **Activités de développement** :
  - `S3-D1` : Implémenter `UlinziPatrolEnv` v1 (décision aux jonctions/fin d'arête, unité `m/s` correcte, `libsumo`/TraCI isolé).
  - `S3-D2` : Implémenter `action_masks()` et vérifier la compatibilité avec `MaskablePPO` (`sb3-contrib`).
  - `S3-D3` : Écrire la suite de tests unitaires anti-*reward hacking* (test stationnement sur *hot spot*, test stationnement devant alerte, test validité de masque).
- **Activités scientifiques** :
  - `S3-R1` : Finaliser `RESEARCH_GAP_ANALYSIS.md` à partir des fiches de S2.
  - `S3-R2` : Rédiger la formulation mathématique complète du Semi-MDP ($\mathcal{S}, \mathcal{A}(s), \Delta t_k, \gamma^{\Delta t_k}$).
  - `S3-R3` : Concevoir théoriquement la récompense (fraîcheur avec période réfractaire + PBRS pour alerte + entropie) et les métriques (couverture, réponse, équité, entropie).
- **Livrables** : `RESEARCH_GAP_ANALYSIS.md`, `rl_engine/environment.py`, `tests/test_environment.py`.
- **Critères d'acceptation** : `pytest` passe à 100 % ; aucun scénario dégénéré ne dépasse une patrouille réelle en récompense.
- **Dépendances** : `S2-D1`, `S2-R3`.
- **Risques** : Désynchronisation entre événements de fin d'arête SUMO et pas Gymnasium → *Mitigation* : tests unitaires pas-à-pas sur petit sous-graphe contrôlé.

---

## Semaine 4 : Premiers Entraînements, Ablations & Vérification de Nouveauté (`M4`)
- **Objectifs** : Exécuter les premiers entraînements réels sur i5-8350U, prouver l'apport du masquage et du PBRS par ablations, et vérifier formellement la nouveauté face aux articles les plus proches.
- **Activités de développement** :
  - `S4-D1` : Créer le pipeline d'entraînement reproductible (`train.py` multi-seeds, CSV/TensorBoard, profilage temps CPU).
- **Activités d'expérimentation & scientifiques** :
  - `S4-E1` : Benchmark `PPO naïf (sans masking)` vs `MaskablePPO Semi-MDP`.
  - `S4-E2` : Ablation récompense & entropie (avec/sans PBRS, avec/sans contrainte d'entropie).
  - `S4-R1` : Comparaison quantitative `MaskablePPO` vs Baselines (Aléatoire et Heuristique gloutonne).
  - `S4-R2` : Tableau comparatif de nouveauté face aux 3–5 papiers les plus proches (`SCIENTIFIC_CONTRIBUTION.md`).
  - `S4-M1` : Rédiger `METHODOLOGY.md` v1 et bilan de mi-parcours.
- **Livrables** : Courbes réelles TensorBoard/CSV, premiers modèles `.zip`, `SCIENTIFIC_CONTRIBUTION.md`, `METHODOLOGY.md`.
- **Critères d'acceptation** : Le temps d'entraînement est maîtrisé sur i5-8350U ; si l'heuristique gloutonne bat le RL sur une métrique, le diagnostic honnête et l'ajustement sont documentés.
- **Dépendances** : `S3-D3`, `S2-D3`.
- **Risques** : Temps d'entraînement trop long sur CPU → *Mitigation* : utiliser `libsumo` (sans TCP), limiter le pas de décision aux intersections, ajuster la taille du périmètre pilote.

---

## Semaine 5 : Robustesse *Sim-to-Real* & Architecture Backend (`M5`)
- **Objectifs** : Ajouter la dimension *Domain Randomization* / tests hors distribution (Piste 2) et bâtir le cœur du backend FastAPI + PostgreSQL connecté au moteur RL.
- **Activités de développement** :
  - `S5-D1` : Générateurs de perturbations SUMO (densité trafic ×0.5 à ×2, fermeture temporaire d'arêtes, dérive dynamique de `hotspots`).
  - `S5-D2` : Backend FastAPI + SQLAlchemy + PostgreSQL (`alerts`, `patrol_logs`, `hotspots`, `simulation_runs`).
  - `S5-D3` : Endpoints REST + conversion bidirectionnelle SUMO $(x,y) \leftrightarrow$ GPS (lat, lon).
  - `S5-D4` : Bridge simulation temps réel (thread/worker d'inférence `MaskablePPO` + flux WebSocket/SSE).
- **Activités scientifiques & expérimentales** :
  - `S5-R1` : Formaliser le protocole *Domain Randomization* et les scénarios OOD.
  - `S5-E1` : Entraîner `MaskablePPO-DR` et comparer à `MaskablePPO` nominal et à l'heuristique sur scénarios de stress OOD.
- **Livrables** : API FastAPI opérationnelle avec DB PostgreSQL, résultats de robustesse OOD dans `EXPERIMENTS.md`.
- **Critères d'acceptation** : Swagger `/docs` opérationnel ; l'envoi d'une alerte API modifie bien l'état du simulateur RL en temps réel.
- **Dépendances** : `S4-E2`, PostgreSQL configuré.
- **Risques** : Conflits de concurrence entre boucle FastAPI async et appel synchrone TraCI → *Mitigation* : isoler la boucle SUMO dans un worker dédié communiquant par file thread-safe.

---

## Semaine 6 : Plateforme Web Interactive & Convergence Système (`M6`)
- **Objectifs** : Développer le frontend Next.js + Leaflet sans bugs de rendu et valider l'intégration complète *Human-in-the-Loop*.
- **Activités de développement** :
  - `S6-D1` : Initialiser Next.js + TypeScript + Leaflet (import dynamique client, gestion propre des calques).
  - `S6-D2` : Carte Goma temps réel (position patrouille animée, trace récente, *hot spots* pondérés, alertes actives).
  - `S6-D3` : Panneau opérationnel (création d'alerte au clic sur la carte, modification en direct de la priorité d'un *hot spot*, KPIs en direct).
  - `S6-D4` : Tests d'intégration complets bout-en-bout.
- **Activités scientifiques** :
  - `S6-R1` : Étude de cas *Human-in-the-Loop* : mesurer et tracer comment la politique s'adapte en temps réel lors d'une alerte humaine ou d'une repondération de risque.
- **Livrables** : Plateforme web Ulinzi complète et fonctionnelle en local, logs de démonstration *Human-in-the-Loop*.
- **Critères d'acceptation** : Un clic sur la carte crée une alerte en DB, la transmet au moteur RL et déroute visuellement la patrouille sur la carte sans fuite mémoire ni erreur console.
- **Dépendances** : `S5-D3`, `S5-D4`.
- **Risques** : Dérive fonctionnelle sur le design UI → *Mitigation* : interface sobre, lisible et centrée sur les métriques utiles à la démonstration scientifique.

---

## Semaine 7 : Campagne Statistique Finale & Rédaction Chapitres 1–3 (`M7`)
- **Objectifs** : Exécuter les expériences finales multi-seeds, générer automatiquement figures/tableaux depuis les logs bruts, et rédiger les Chapitres 1 à 3 du mémoire.
- **Activités de développement & expérimentation** :
  - `S7-E1` : Campagne finale multi-seeds (5+ seeds par modèle/baseline) + intervalles de confiance à 95 % et tests non paramétriques (Wilcoxon / Mann-Whitney).
  - `S7-E2` : Analyse qualitative des trajectoires et étude honnête des cas d'échec (goulots, alertes simultanées).
  - `S7-D1` : Scripts Python générant automatiquement graphiques et tableaux LaTeX depuis les CSV bruts.
- **Activités scientifiques** :
  - `S7-R1` : Rédiger Chapitre 1 (État de l'art) et Chapitre 2 (Analyse, Semi-MDP & Architecture) dans `doc/memoire/`.
  - `S7-R2` : Rédiger Chapitre 3 (Implémentation & Résultats vérifiés).
- **Livrables** : Figures/tableaux reproductibles, `EXPERIMENTS.md` complet, Chapitres 1–3 en LaTeX compilables.
- **Critères d'acceptation** : Chaque chiffre du mémoire correspond exactement à un fichier CSV et un script de tracé vérifiables.
- **Dépendances** : `S5-E1`, `S6-D4`.
- **Risques** : Manque de temps pour 5 seeds complets → *Mitigation* : lancer les runs longs la nuit en S6/début S7.

---

## Semaine 8 : Consolidation, Discussion Critique & Soutenance (`M8`)
- **Objectifs** : Rédiger une discussion scientifique lucide, finaliser la documentation GitHub, vérifier l'intégralité des citations et préparer la soutenance orale.
- **Activités de développement** :
  - `S8-D1` : Nettoyage final du dépôt, `README.md` reproductible en une commande, enregistrement vidéo de démonstration.
- **Activités scientifiques & management** :
  - `S8-R1` : Rédiger Chapitre 4 (Discussion critique, limites *Sim-to-Real*, données synthétiques, perspectives MARL) + Introduction & Conclusion.
  - `S8-R2` : Audit complet de la bibliographie BibTeX et compilation LaTeX sans erreur.
  - `S8-M1` : Diaporama de soutenance + session de soutenance blanche (défense face aux questions difficiles).
- **Livrables** : Mémoire PDF final, dépôt GitHub propre, vidéo de démo, slides de soutenance.
- **Critères d'acceptation** : Zéro chiffre non traçable, zéro référence inventée, soutenance blanche réussie.
