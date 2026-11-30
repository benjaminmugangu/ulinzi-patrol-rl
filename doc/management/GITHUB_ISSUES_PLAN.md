# Plan d'Organisation GitHub & Catalogue des 44 Tickets Granulaires

> **Dépôt cible** : `https://github.com/benjaminmugangu/ulinzi-patrol-rl` (à initialiser dans `E:\MEMOIRE_MASTER2` après validation).  
> **Principe** : Chaque semaine est découpée en **4 à 6 tickets atomiques et pédagogiques** distinguant explicitement Développement (`[DEV]`), Recherche (`[RESEARCH]`), Expérimentation (`[EXP]`) et Gestion/Documentation (`[DOC]`).

---

## 1. Labels, Milestones et Tableau Kanban (GitHub Projects)

### Labels proposés
- **Nature** : `type:dev`, `type:research`, `type:experiment`, `type:docs`
- **Priorité** : `priority:P0-critical`, `priority:P1-high`, `priority:P2-normal`
- **Semaine** : `week:S1` ... `week:S8`
- **Statut / Revue** : `status:blocked`, `review:supervisor`

### Milestones (8 jalons)
- `M1 - S1 : Cadrage & Réseau SUMO Goma`
- `M2 - S2 : État de l'art vérifié & Baselines`
- `M3 - S3 : Research Gaps & Semi-MDP`
- `M4 - S4 : Entraînements, Ablations & Nouveauté`
- `M5 - S5 : Robustesse OOD & Backend FastAPI`
- `M6 - S6 : Frontend Leaflet & Intégration`
- `M7 - S7 : Campagne Finale & Rédaction Chap. 1-3`
- `M8 - S8 : Consolidation, Discussion & Soutenance`

### Colonnes GitHub Project
`Backlog` → `Prêt cette semaine` → `En cours` → `En auto-évaluation / Revue` → `Validé (Terminé)`

---

## 2. Spécification détaillée des tickets — Semaine 1 (`M1`) et Semaine 2 (`M2`)

### Semaine 1 : Cadrage, Environnement & Réseau SUMO Goma (`M1`)

#### Ticket `S1-R1` — `[RESEARCH] Maîtrise du formalisme MDP/Semi-MDP et verrouillage des questions de recherche`
- **Objectif** : Comprendre et formaliser les concepts fondamentaux (MDP, Bellman, Semi-MDP, PPO vs MaskablePPO, PBRS) et finaliser `RESEARCH_OBJECTIVES.md`.
- **Contexte** : Avant de coder, il faut pouvoir expliquer devant Dr. Abed chaque choix théorique sans dépendre d'un document préparé à l'avance.
- **Tâches** :
  - [ ] Étudier la différence entre MDP à pas fixe et Semi-MDP événementiel ($\Delta t$ variable).
  - [ ] Comprendre mathématiquement pourquoi la récompense naïve provoque du *reward hacking* et comment le PBRS l'évite.
  - [ ] Valider les questions RQ1–RQ4 et hypothèses H1–H4 dans `doc/research/RESEARCH_OBJECTIVES.md`.
- **Livrables** : `RESEARCH_OBJECTIVES.md` finalisé + réponses écrites personnelles à 3 questions de défense orale.
- **Critères d'acceptation** : Être en mesure d'expliquer à voix haute, sans notes, la différence Semi-MDP vs MDP, RL vs heuristique gloutonne, et la portée des hypothèses formulées.
- **Dépendances** : Aucune | **Priorité** : `P0-critical` | **Semaine** : `S1`

#### Ticket `S1-D1` — `[DEV] Initialisation Git et configuration environnement Python 3.11 + SUMO/libsumo`
- **Objectif** : Configurer un environnement d'exécution propre, isolé et reproductible sur Windows.
- **Contexte** : Sur ce poste, la commande `python` pointe vers l'alias Windows Store défaillant alors que Python 3.11 est installé dans `Local\Programs\Python\Python311`, et PostgreSQL n'est pas dans le PATH. Ces deux points doivent être résolus dès ce ticket.
- **Tâches** :
  - [ ] Initialiser le dépôt Git local dans `E:\MEMOIRE_MASTER2` et lier le remote GitHub.
  - [ ] Créer `.venv` explicitement avec `Python311\python.exe`.
  - [ ] Installer et vérifier les imports : `gymnasium`, `stable-baselines3`, `sb3-contrib`, `torch`, `networkx`, `traci`, `libsumo`, `pytest`.
  - [ ] Vérifier l'accès à PostgreSQL (port, utilisateur dédié, test de connexion).
- **Livrables** : `requirements.txt` épinglé + script de diagnostic `tests/check_env_setup.py`.
- **Critères d'acceptation** : `python -c "import libsumo, sb3_contrib, gymnasium"` retourne code 0 dans `.venv`.
- **Dépendances** : Aucune | **Priorité** : `P0-critical` | **Semaine** : `S1`

#### Ticket `S1-D2` — `[DEV] Extraction OpenStreetMap de Goma et conversion réseau SUMO`
- **Objectif** : Obtenir un fichier réseau SUMO propre et représentatif d'une zone réaliste de Goma (ex. axe Himbi – Centre / Marché Central – Volcan).
- **Contexte** : Le réseau doit être assez réaliste pour refléter la topologie de Goma tout en restant rapide à simuler sur un CPU `i5-8350U`.
- **Tâches** :
  - [ ] Définir la boîte englobante GPS (bounding box) et documenter le périmètre choisi.
  - [ ] Télécharger `sumo/goma.osm` (via Overpass/OSM) et exécuter `netconvert` avec options adaptées (nettoyage géométrie, sens de circulation, jonctions).
  - [ ] Documenter la commande exacte dans un script reproductible `sumo/build_network.ps1`.
- **Livrables** : `sumo/goma.osm`, `sumo/goma.net.xml`, `sumo/build_network.ps1`.
- **Critères d'acceptation** : `sumo/goma.net.xml` se charge sans erreur fatale et son nombre de nœuds/arêtes est journalisé.
- **Dépendances** : `S1-D1` | **Priorité** : `P0-critical` | **Semaine** : `S1`

#### Ticket `S1-D3` — `[DEV] Audit topologique du graphe SUMO et visualisation sous SUMO-GUI`
- **Objectif** : Garantir que le réseau routier extrait ne comporte pas de pièges topologiques (îlots déconnectés ou culs-de-sac bloquants) avant tout apprentissage RL.
- **Contexte** : Les exports OSM bruts contiennent souvent des ruelles non connectées ou des tronçons sans demi-tour qui font échouer `traci.vehicle.changeTarget()` ou bloquent le véhicule.
- **Tâches** :
  - [ ] Écrire `sumo/audit_network.py` pour calculer : nombre de nœuds, arêtes valides, composantes fortement connexes (SCC), degré sortant moyen/min/max.
  - [ ] Filtrer ou re-générer le réseau sur sa plus grande composante fortement connexe (`--keep-edges.components 1` ou filtrage dédié).
  - [ ] Vérifier visuellement les grands axes dans `sumo-gui`.
- **Livrables** : `sumo/audit_network.py` + rapport métrique du graphe.
- **Critères d'acceptation** : 100 % des arêtes patrouillables appartiennent à une même composante fortement connexe.
- **Dépendances** : `S1-D2` | **Priorité** : `P0-critical` | **Semaine** : `S1`

#### Ticket `S1-D4` — `[DEV] Génération du trafic ambiant et définition paramétrique initiale des Hot Spots`
- **Objectif** : Créer une configuration SUMO complète (`goma.sumocfg`) avec trafic réaliste et une configuration initiale paramétrique `sumo/hotspots.json`.
- **Contexte** : En l'absence de données criminelles officielles, les *hot spots* sont définis explicitement comme des paramètres synthétiques ancrés sur des points géographiques réels de Goma.
- **Tâches** :
  - [ ] Générer `sumo/goma.rou.xml` via `randomTrips.py` + `duarouter` (en excluant les trajets invalides).
  - [ ] Créer `sumo/hotspots.json` (coordonnées GPS vérifiées sur la zone extraite, priorité initiale, rayon, description).
  - [ ] Écrire le script de conversion et validation GPS $\to$ SUMO $(x,y)$ vérifiant que chaque *hot spot* est proche d'une arête patrouillable valide.
- **Livrables** : `sumo/goma.sumocfg`, `sumo/goma.rou.xml`, `sumo/hotspots.json`, `sumo/convert_hotspots.py`.
- **Critères d'acceptation** : `sumo -c sumo/goma.sumocfg` simule 3 600 s sans téléportation anormale ni blocage ; chaque *hot spot* est associé à des arêtes valides.
- **Dépendances** : `S1-D3` | **Priorité** : `P0-critical` | **Semaine** : `S1`

#### Ticket `S1-M1` — `[DOC] Finalisation de la proposition pour Dr. Abed Wa MUHINDO et préparation Réunion 1`
- **Objectif** : Préparer un dossier clair et professionnel présentant la vision, le planning de 60 jours, l'organisation GitHub et la démarche scientifique.
- **Contexte** : Initiative personnelle soumise à l'appréciation de l'encadreur, sans ton directif.
- **Tâches** :
  - [ ] Relire et ajuster `doc/management/SUPERVISOR_PROPOSAL.md`.
  - [ ] Rédiger le message d'accompagnement uniquement après validation du document.
  - [ ] Préparer l'ordre du jour et les supports de la Réunion 1 (`MEETING_NOTES.md`).
- **Livrables** : `SUPERVISOR_PROPOSAL.md` finalisé + message d'envoi approuvé.
- **Critères d'acceptation** : Maîtriser oralement l'intégralité du contenu proposé dans ce document.
- **Dépendances** : `S1-R1` | **Priorité** : `P0-critical` | **Semaine** : `S1`

---

### Semaine 2 : État de l'Art Vérifié & Baselines de Référence (`M2`)

#### Ticket `S2-R1` — `[RESEARCH] Recherche bibliographique systématique multi-bases`
- **Objectif** : Exécuter et documenter un protocole de recherche reproductible sur Google Scholar, IEEE Xplore, ACM DL, SpringerLink, ScienceDirect, arXiv et Semantic Scholar.
- **Tâches** :
  - [ ] Définir les chaînes de requêtes exactes (patrol routing RL, DPRP, Stackelberg security games, SUMO + RL, action masking graph RL, domain randomization).
  - [ ] Journaliser dates, bases interrogées, requêtes, nombre de résultats retenus et critères d'inclusion/exclusion.
- **Livrables** : Protocole de recherche documenté dans `LITERATURE_REVIEW.md`.
- **Critères d'acceptation** : Au moins 15 articles candidats pertinents et vérifiables (avec URL/DOI/arXiv ID).
- **Dépendances** : `S1-R1` | **Priorité** : `P0-critical` | **Semaine** : `S2`

#### Ticket `S2-R2` — `[RESEARCH] Rédaction de 12–15 fiches de lecture critiques`
- **Objectif** : Extraire pour chaque article clé : problème, objectif, méthodologie, modèle/simulateur, résultats, limites et positionnement face à Ulinzi.
- **Tâches** :
  - [ ] Lire en profondeur les papiers centraux (`Palma-Borda 2025`, `Majumdar 2025`, `Joe 2022`, `Repasky 2024`, `Brown STREETS`, `Roy & Srivastava`, `Huang & Ontañón`, `Ng et al. 1999`, etc.).
  - [ ] Vérifier chaque DOI / année / auteur (zéro citation non vérifiée).
- **Livrables** : Fiches analytiques complètes dans `LITERATURE_REVIEW.md` et `REFERENCES.md`.
- **Critères d'acceptation** : Toutes les références disposent d'un identifiant vérifié et d'une analyse critique personnelle.
- **Dépendances** : `S2-R1` | **Priorité** : `P0-critical` | **Semaine** : `S2`

#### Ticket `S2-R3` — `[RESEARCH] Matrice comparative de l'état de l'art`
- **Objectif** : Construire un tableau comparatif structuré croisant : type d'environnement (grille / graphe abstrait / SUMO), tâche (proactif / réactif / bi-objectif), imprévisibilité, robustesse données rares, algorithme.
- **Livrables** : Tableau comparatif dans `LITERATURE_REVIEW.md`.
- **Critères d'acceptation** : Les trous dans la matrice font apparaître visuellement le positionnement d'Ulinzi.
- **Dépendances** : `S2-R2` | **Priorité** : `P0-critical` | **Semaine** : `S2`

#### Ticket `S2-D1` — `[DEV] Parseur de graphe routier SUMO (NetworkX)`
- **Objectif** : Construire la représentation orientée du réseau SUMO en mémoire (`rl_engine/graph_utils.py`) pour permettre le calcul de plus courts chemins, d'arêtes adjacentes et de distances réseau réelles.
- **Tâches** :
  - [ ] Parser `goma.net.xml` (`sumolib` ou XML) : nœuds, arêtes valides, longueurs, vitesses limites, connexions sortantes réelles entre arêtes.
  - [ ] Fournir des fonctions rapides : `get_outgoing_edges(edge_id)`, `shortest_path_travel_time(e1, e2)`, `nearest_valid_edge(x, y)`.
- **Livrables** : `rl_engine/graph_utils.py` + tests unitaires `tests/test_graph_utils.py`.
- **Critères d'acceptation** : Les chemins calculés respectent les sens uniques et les connexions réelles SUMO.
- **Dépendances** : `S1-D3` | **Priorité** : `P0-critical` | **Semaine** : `S2`

#### Ticket `S2-D2` — `[DEV] Implémentation Baseline 1 : Patrouille aléatoire valide sur graphe`
- **Objectif** : Implémenter une patrouille aléatoire propre qui choisit uniformément parmi les **arêtes sortantes valides** à chaque intersection (et non parmi toute la ville au hasard).
- **Livrables** : Classe `RandomGraphPatrolPolicy` dans `rl_engine/baselines.py`.
- **Critères d'acceptation** : Le véhicule navigue en continu 3 600 s dans SUMO sans blocage ni téléportation.
- **Dépendances** : `S2-D1` | **Priorité** : `P0-critical` | **Semaine** : `S2`

#### Ticket `S2-D3` — `[DEV] Implémentation Baseline 2 : Heuristique gloutonne intelligente + Benchmark initial`
- **Objectif** : Implémenter la baseline compétitive (`score = priorité × temps_sans_visite` + déviation immédiate par plus court chemin vers l'alerte active) et mesurer les 2 baselines sur un même protocole.
- **Livrables** : Classe `GreedyPriorityPatrolPolicy` + script `rl_engine/eval_baselines.py` + résultats initiaux dans `EXPERIMENTS.md`.
- **Critères d'acceptation** : Benchmark reproductible sur 10 épisodes enregistrant couverture, temps de réponse, équité et entropie de transition.
- **Dépendances** : `S2-D2`, `S1-D4` | **Priorité** : `P0-critical` | **Semaine** : `S2`

---

## 3. Vue structurée des tickets granulaires — Semaines 3 à 8 (`M3` à `M8`)

*(Le détail complet de chaque ticket S3–S8 suivra exactement le même format avec objectifs, tâches, critères d'acceptation et dépendances au fil de la progression hebdomadaire.)*

### Semaine 3 (`M3`) — Lacunes Scientifiques & Conception Semi-MDP (6 tickets)
- `S3-R1 [RESEARCH]` Formalisation des *Research Gaps* (`RESEARCH_GAP_ANALYSIS.md`) — `P0`
- `S3-R2 [RESEARCH]` Modélisation mathématique du Semi-MDP événementiel aux jonctions (états, actions masquées, $\Delta t_k$) — `P0`
- `S3-R3 [RESEARCH]` Conception de la récompense anti-*reward hacking* (fraîcheur + période réfractaire + PBRS + entropie) & définition formelle des KPIs — `P0`
- `S3-D1 [DEV]` Implémentation `UlinziPatrolEnv` v1 sous `libsumo` / TraCI isolé (décision aux jonctions, unités `m/s`) — `P0`
- `S3-D2 [DEV]` Implémentation du masquage d'actions (`action_masks()`) et vérification `MaskablePPO` (`sb3-contrib`) — `P0`
- `S3-D3 [DEV]` Suite de tests unitaires anti-*reward hacking* et vérification `check_env()` — `P0`

### Semaine 4 (`M4`) — Entraînements, Ablations & Vérification de Nouveauté (6 tickets)
- `S4-D1 [DEV]` Pipeline d'entraînement reproductible (`train.py` multi-seeds, profilage CPU i5-8350U, TensorBoard/CSV) — `P0`
- `S4-E1 [EXP]` Expérience comparative : PPO naïf (sans masking) vs `MaskablePPO` Semi-MDP — `P0`
- `S4-E2 [EXP]` Étude d'ablation : impact du PBRS, de la période réfractaire et du coefficient d'entropie — `P0`
- `S4-R1 [RESEARCH]` Benchmark critique face aux Baselines (Aléatoire + Heuristique gloutonne) — `P0`
- `S4-R2 [RESEARCH]` Vérification de nouveauté : tableaux comparatifs détaillés vs les 3–5 articles les plus proches (`SCIENTIFIC_CONTRIBUTION.md`) — `P0`
- `S4-M1 [DOC]` Rédaction `METHODOLOGY.md` v1 et bilan scientifique de mi-parcours (Réunion 4) — `P0`

### Semaine 5 (`M5`) — Robustesse *Sim-to-Real* & Backend FastAPI (6 tickets)
- `S5-R1 [RESEARCH]` Protocole de *Domain Randomization* et scénarios de stress *Out-of-Distribution* (rareté de données) — `P0`
- `S5-D1 [DEV]` Générateurs de perturbations SUMO (densité trafic variable, fermetures d'axes, dérive dynamique de `hotspots`) — `P0`
- `S5-E1 [EXP]` Entraînement `MaskablePPO-DR` et évaluation de robustesse OOD vs nominal et heuristique — `P0`
- `S5-D2 [DEV]` Modèles SQLAlchemy + PostgreSQL (`alerts`, `patrol_logs`, `hotspots`, `simulation_runs`) — `P1`
- `S5-D3 [DEV]` API REST FastAPI complète (`/alerts`, `/hotspots`, `/patrol`) + conversion SUMO $(x,y) \leftrightarrow$ GPS — `P1`
- `S5-D4 [DEV]` Worker/Bridge de simulation temps réel piloté par le backend + diffusion WebSocket/SSE — `P1`

### Semaine 6 (`M6`) — Plateforme Web Interactive & Convergence (5 tickets)
- `S6-D1 [DEV]` Initialisation Next.js + TypeScript + composant carte Leaflet (sans erreur SSR ni fuite de marqueurs) — `P1`
- `S6-D2 [DEV]` Visualisation temps réel (patrouille animée, trace récente, *hot spots* pondérés, alertes) — `P1`
- `S6-D3 [DEV]` Panneau de commande *Human-in-the-Loop* (création d'alerte au clic, édition dynamique des poids de risque, métriques live) — `P1`
- `S6-D4 [DEV]` Tests d'intégration end-to-end (Frontend $\leftrightarrow$ API $\leftrightarrow$ DB $\leftrightarrow$ SUMO/RL) — `P1`
- `S6-R1 [RESEARCH]` Évaluation de la boucle *Human-in-the-Loop* (réactivité lors d'alertes injectées et repondérations) — `P1`

### Semaine 7 (`M7`) — Campagne Statistique Finale & Rédaction Chap. 1–3 (5 tickets)
- `S7-E1 [EXP]` Campagne finale multi-seeds (5+ seeds, intervalles de confiance 95 %, tests statistiques non paramétriques) — `P0`
- `S7-E2 [EXP]` Analyse qualitative des trajectoires et étude honnête des cas d'échec — `P0`
- `S7-D1 [DEV]` Scripts de génération automatique des graphiques et tableaux LaTeX depuis les CSV bruts — `P0`
- `S7-R1 [RESEARCH]` Rédaction Chapitre 1 (État de l'art) et Chapitre 2 (Analyse, Semi-MDP & Architecture) — `P0`
- `S7-R2 [RESEARCH]` Rédaction Chapitre 3 (Implémentation & Résultats vérifiés) — `P0`

### Semaine 8 (`M8`) — Consolidation, Discussion & Soutenance (4 tickets)
- `S8-R1 [RESEARCH]` Rédaction Chapitre 4 (Discussion critique, limites, perspectives) + Introduction & Conclusion — `P0`
- `S8-D1 [DEV]` Nettoyage final dépôt GitHub, `README.md` reproductible et vidéo de démo — `P1`
- `S8-R2 [RESEARCH]` Audit intégral BibTeX, citations, cohérence chiffres/tableaux et compilation LaTeX PDF — `P0`
- `S8-M1 [DOC]` Support de soutenance et simulation orale (défense face aux questions critiques du jury) — `P0`

---

## 4. Préparation des accès et invitations GitHub *(NE PAS ENVOYER SANS AUTORISATION)*

Une fois le dépôt `https://github.com/benjaminmugangu/ulinzi-patrol-rl` créé et validé :
1. **Rôles suggérés (Settings → Collaborators)** :
   - **Dr. Abed Wa MUHINDO** (Encadreur) : accès **Maintain** ou **Write** (ou **Triage/Read** selon sa préférence) pour suivre les *Issues*, *Milestones* et commenter les documents de recherche.
   - **Prof. BARAKA MUSHAGE Olivier** (Directeur) : accès **Read** ou **Triage** pour consultation de l'avancement, des livrables et des rapports hebdomadaires sans surcharge opérationnelle.
2. **Brouillon d'invitation à préparer au moment du partage (après Réunion 1)** :
   - Ne sera envoyé qu'après autorisation explicite et une fois que leurs identifiants ou adresses email GitHub auront été communiqués.
