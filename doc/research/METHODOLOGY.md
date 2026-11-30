# Méthodologie Technique et Scientifique (Document évolutif)

> **Statut** : Squelette initial — sera formalisé mathématiquement en **Semaine 3 (`S3-R2`, `S3-R3`)** et mis à jour après les ablations de **Semaine 4**.

---

## 1. Modélisation du réseau routier de Goma
- Extraction OpenStreetMap d'une zone pilote réaliste et connexe de Goma (ex. axe Himbi – Centre / Marché Central – Rond-point Volcan).
- Conversion via `netconvert` et vérification stricte de la **composante fortement connexe** (aucun cul-de-sac piégeant le véhicule).
- Simulation microscopique sous **SUMO 1.18.0** pilotée par **`libsumo`** (mode *headless* rapide pour l'entraînement et les benchmarks) et **TraCI** (visualisation `sumo-gui` et démonstration plateforme).

## 2. Formulation Semi-MDP (à détailler en `S3-R2`)
- **Décision événementielle** : L'agent est interrogé uniquement lorsqu'il atteint l'extrémité d'une arête / approche d'une intersection (ou lorsqu'une alerte urgente survient), avec durée physique variable $\Delta t_k$ entre deux décisions $k$ et $k+1$.
- **Espace d'actions masqué** : Choix parmi les arêtes sortantes valides connectées au nœud courant (ou sous-graphe local), avec masque binaire $m(s_k) \in \{0,1\}^{|\mathcal{A}|}$ appliqué par `MaskablePPO`.
- **Espace d'états $s_k$** : Position normalisée, vitesse en $\text{m/s}$, caractéristiques locales/globales des *hot spots* (priorité, temps écoulé depuis la dernière visite, distance réseau approximée), état d'alerte active.
- **Actualisation Semi-MDP** : Facteur $\gamma^{\Delta t_k}$ (à préciser et justifier en `S3-R2`).

## 3. Fonction de récompense anti-*reward hacking* (à formaliser en `S3-R3`)
- **Couverture** : Récompense attribuée à l'entrée / passage dans un *hot spot* pondérée par priorité et fraîcheur normalisée, avec **période réfractaire** empêchant les gains répétés par stationnement ou demi-tour immédiat.
- **Réactivité aux alertes** : Utilisation du **Potential-Based Reward Shaping** $F(s, s') = \gamma^{\Delta t}\Phi(s') - \Phi(s)$ (où $\Phi(s)$ décroît avec la distance à l'alerte active) + pénalité temporelle tant que l'alerte n'est pas atteinte + prime terminale de résolution.
- **Imprévisibilité** : Régularisation d'entropie (`ent_coef`) et métrique d'entropie des séquences de visite.

## 4. Robustesse (*Domain Randomization* — Semaine 5)
- Paramètres randomisés entre épisodes : flux de trafic ambiant, fermetures temporaires d'arêtes, profil de priorité horaire/dérivant des *hot spots*, taux d'arrivée des alertes.

## 5. Architecture logicielle de la plateforme `Ulinzi`
- **Moteur RL (`rl_engine/`)** : Environnement Gymnasium, entraînement `MaskablePPO`, baselines et évaluation reproductible.
- **Backend (`backend/`)** : API FastAPI + PostgreSQL (tables `alerts`, `patrol_logs`, `hotspots`, `simulation_runs`) + WebSocket/SSE vers le simulateur.
- **Frontend (`frontend/`)** : Dashboard Next.js + carte Leaflet interactive (sans accumulation de calques) connectée en temps réel.
