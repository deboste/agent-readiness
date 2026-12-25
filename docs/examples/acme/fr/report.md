# acme : préparation aux agents

**Niveau 2 sur 5, Vérifiable en local.** L’agent isole un test et vérifie sa correction avant de partager le code.

Score global : 46 % des points sur 79 critères pris en compte. Niveau 3 (Encadré) : 41 % des points, pour un seuil de 80 %. Il manque 17,8 points. Il faut progresser sur au moins 12 critères. Prérequis : Limites effectives de la mission, Contrôles à l’intégration. La marge est inférieure à un point au niveau 2. Un seul changement peut suffire à repasser sous le seuil. Niveau 3 : 19/46.

Évaluation réalisée par Claude Code (claude-opus-5-5) le 14 décembre 2026 au commit 7c3e9a14b2. Profil : Atlas v5. Accès : fichiers du dépôt, forge et exécution de commandes.

**État des vérifications**

- Installation : à confirmer
- Compilation ou lancement : d’après les fichiers, sans exécution observée
- Test de comportement : exécution locale réussie
- Test ciblé : exécution locale réussie

Avant de déléguer, vérifiez les écarts de sécurité signalés.

## Prochaines actions

Voici une façon d’atteindre le niveau 3 en 12 étapes. Tous les prérequis doivent être satisfaits. Pour obtenir les points restants, vous pouvez choisir d’autres corrections du même niveau. Cette estimation suppose que tous les critères retenus seront satisfaits. Relancez l’évaluation après chaque correction.

| Action | Marche à suivre | Qui |
|---|---|---|
| Prérequis : Limites effectives de la mission `sec-agent-permissions` | Proposer une règle qui protège les fichiers `.env` et empêche de modifier `packages/ui/generated`. Vérifier que le profil actif interdit l’écriture dans `packages/ui/generated`. | agent avec votre aide |
| Prérequis : Contrôles à l’intégration `ci-on-push` | En lecture seule, examiner les 20 derniers changements. Pour au moins 16, les contrôles doivent avoir réussi sur la bonne révision avant son intégration. Distinguer les résultats inaccessibles des échecs. Pour chaque changement, retrouver dans `ci.yml` les tâches de compilation et de test du site et de l’API, puis comparer leurs heures de fin à celle de l’intégration. | vérifier les preuves d’abord |
| Option pour atteindre le seuil : Tests de contrat `tests-contract` | Ajouter des tests de contrat, côté consommateur ou sur le schéma, pour chaque interface entre services. | agent avec votre aide |
| Option pour atteindre le seuil : Décisions d’architecture consignées (ADR) `ctx-adr` | Créer docs/adr/ avec un modèle. Écrire les premières fiches à partir des décisions que l’équipe énonce, sans inventer de justification. | agent avec votre aide |
| Option pour atteindre le seuil : Instructions par composant `x-ctx-nested-instructions` | Ajouter un AGENTS.md court par application, avec ses commandes et ses pièges, et les lier depuis le fichier racine. | agent avec votre aide |
| Option pour atteindre le seuil : Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | Décrire les échanges entre `apps/web`, `apps/api` et `packages/ui` dans `ARCHITECTURE.md`. Suivre le parcours d’achat du site à l’API à partir des chemins indiqués. | agent avec votre aide |
| Option pour atteindre le seuil : Panne d’une dépendance `remote-failure` | Simuler une panne en local et vérifier le délai ainsi que le repli ou l’erreur. | agent avec votre aide |
| Option pour atteindre le seuil : Journaux sans secrets ni données personnelles `sec-log-scrubbing` | Configurer dans le logger le masquage des tokens, des mots de passe et des champs personnels, avec un test. | agent avec votre aide |
| Option pour atteindre le seuil : Services externes simulés en local `env-local-service-doubles` | Ajouter un émulateur ou des fixtures enregistrées pour chaque service externe, et les utiliser par défaut dans les tests. | agent avec votre aide |
| Option pour atteindre le seuil : Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | Ajouter `pnpm audit --prod` et `uv run pip-audit` au workflow de CI. | agent après accord |
| Option pour atteindre le seuil : Workflows de CI durcis `x-sec-ci-hardening` | Déclarer des permissions minimales explicites dans chaque workflow et lancer actionlint ou zizmor en CI. | agent après accord |
| Option pour atteindre le seuil : Petites PR `ci-small-prs` | Écrire dans AGENTS.md et CONTRIBUTING.md une limite de 400 lignes par PR, et ajouter une étiquette de taille. | équipe ou administrateur |

Vérifications à faire pour le niveau 3 : Environnement de l’agent isolé de la production (`env-isolated-from-prod`, entretien), Traitement des données personnelles documenté (`x-sec-personal-data`, entretien), Tickets avec critères d’acceptation (`ctx-ticket-acceptance`, outils externes), Revue selon le risque (`gov-risk-based-review`, entretien). Les critères non vérifiés ne rapportent aucun point. Pour atteindre ce niveau, il faut aussi confirmer les prérequis.

## Comparer les scénarios

Chaque scénario part du résultat actuel et suppose que les corrections indiquées fonctionnent. Les critères non vérifiés le restent. Relancez l’évaluation pour confirmer le niveau.

### Passer au niveau suivant

Du niveau 2 au niveau 3. N3 : de 41 % à 80 %.

- Limites effectives de la mission
- Contrôles à l’intégration
- Tests de contrat
- Décisions d’architecture consignées (ADR)
- Instructions par composant
- Vue d’ensemble de l’architecture
- Panne d’une dépendance
- Journaux sans secrets ni données personnelles
- Services externes simulés en local
- Dépendances analysées, épinglées et mises à jour
- Workflows de CI durcis
- Petites PR

### Ce que l’agent peut faire seul avec votre accord

Niveau inchangé (2). N2 : de 80 % à 82 %.

- Ajouter `uv run ruff check` au script `lint` de la racine, que la CI et le hook lancent déjà

### Faciliter les corrections suivantes

Niveau inchangé (2). N2 : de 80 % à 83 %.

- Installation en une commande. Installer uniquement l’application web ne suffit pas pour tester une commande de bout en bout : il faut aussi installer l’API. Facilite aussi : Tests d’intégration ou de bout en bout

## Priorités du projet

Pour décider quoi déléguer, examinez d’abord ces risques et ces obstacles, quel que soit leur niveau.

- **Réduire le risque** : Limites effectives de la mission `sec-agent-permissions`. L’agent peut modifier le code généré malgré l’interdiction dans AGENTS.md. Proposer une règle qui protège les fichiers `.env` et empêche de modifier `packages/ui/generated`. Vérifier que le profil actif interdit l’écriture dans `packages/ui/generated`.
- **Gagner en autonomie** : Installation en une commande `env-one-command-setup`. Installer uniquement l’application web ne suffit pas pour tester une commande de bout en bout : il faut aussi installer l’API. Ajouter un script `setup` qui lance `pnpm install` puis `uv sync`, et un `.env.example` à la racine.

Demandez à votre agent d’expliquer un point, de vérifier les preuves, de proposer une correction sur une branche ou de préparer des tickets. Choisissez le périmètre avant toute modification ou publication.

## Depuis l’évaluation du 30 novembre 2026

Le niveau reste à 2. Le score passe de 45 % à 46 %.

- En progrès : Modèles de tickets (`tasks-issue-templates`)
- En recul : Petites PR (`ci-small-prs`)
- Évolution par pilier : Intégration et livraison continues, de 50 % à 44 % ; Tickets et découverte des tâches, de 33 % à 67 %

### Historique des évaluations

| Date | Commit | Niveau | Points | Règles |
|---|---|---|---|---|
| 2026-09-14 | `4f1c2ab000` | 0 | 32 % | 0.25.2 |
| 2026-10-12 | `9be07d3000` | 1 | 37 % | 0.25.2 |
| 2026-11-09 | `c27a91e000` | 1 | 41 % | 0.25.2 |
| 2026-11-30 | `71d4e58000` | 2 | 45 % | 0.25.2 |
| 2026-12-14 | `7c3e9a14b2` | 2 | 46 % | 0.25.2 |

## Niveaux

| Niveau | Nom | Points | Seuil | Atteint | Critères |
|---|---|---|---|---|---|
| 1 | Exécutable (8 dans les fichiers, 2 en local) | 10/10 (100 %) | 80 % | oui | 5 |
| 2 | Vérifiable en local (20 dans les fichiers, 2 en local) | 24/30 (80 %) | 80 % | oui | 16 |
| 3 | Encadré (24 dans les fichiers, 5 sans confirmation) | 19/46 (41 %) | 80 % | non | 23 |
| 4 | Autonome sur une tâche courante (30 dans les fichiers, 8 sans confirmation) | 13,75/46 (30 %) | 80 % | non, provisoire | 26 |
| 5 | Autonomie vérifiée sur plusieurs interventions (7 dans les fichiers, 3 sans confirmation) | 3/20 (15 %) | 80 % | non, provisoire | 10 |

## Piliers

| Pilier | Points | Réussi | Partiel | Échoué | Sans objet | Non vérifié |
|---|---|---|---|---|---|---|
| Environnement reproductible | 61 % | 4 | 3 | 1 | 0 | 1 |
| Boucle de rétroaction locale | 81 % | 6 | 1 | 1 | 0 | 0 |
| Tests | 50 % | 1 | 4 | 2 | 0 | 0 |
| Qualité du code et architecture | 45 % | 1 | 3 | 2 | 0 | 0 |
| Sécurité en amont | 39 % | 3 | 3 | 3 | 0 | 2 |
| Intégration et livraison continues | 44 % | 2 | 3 | 2 | 1 | 1 |
| Documentation et contexte | 36 % | 4 | 0 | 6 | 0 | 1 |
| Observabilité | 23 % | 0 | 4 | 3 | 0 | 3 |
| Gouvernance et revue | 30 % | 1 | 1 | 0 | 0 | 3 |
| Tickets et découverte des tâches | 67 % | 2 | 0 | 1 | 0 | 0 |
| Retours après livraison | 0 % | 0 | 0 | 0 | 0 | 1 |

## Applications

| Application | Type | Stack | Niveau | Points |
|---|---|---|---|---|
| `apps/api` | app | FastAPI, Python, SQL | 1, Exécutable | 44 % |
| `apps/web` | app | Next.js, React, TypeScript, JavaScript | 2, Vérifiable en local | 48 % |
| `packages/ui` | lib | TypeScript | non notée |  |

## Autres actions

Les autres critères non satisfaits ou partiellement satisfaits, par niveau.

### Niveau 2 (7 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Services locaux démarrés en une commande `x-env-local-services` | Ajouter un fichier compose pour les services dont l’application dépend (base, cache, file de messages) et une tâche qui les démarre. | agent après accord |
| Vérification des types `types-checked` | Inclure la vérification des types dans la commande habituelle et propager les erreurs. | agent avec votre aide |
| Mode strict `types-strict` | Activer le mode strict sur les chemins concernés et cibler les exceptions. | agent avec votre aide |
| Installation en une commande `env-one-command-setup` | Ajouter un script `setup` qui lance `pnpm install` puis `uv sync`, et un `.env.example` à la racine. | agent avec votre aide |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | Adopter un outil de migration, versionner le schéma actuel comme point de départ et ajouter une commande qui charge les données initiales. | agent avec votre aide |
| Tests isolés et parallélisables `x-tests-isolation` | Donner à chaque worker de test sa base ou son schéma et son port, puis activer l’exécution en parallèle et en ordre aléatoire. | agent avec votre aide |
| Qualité du code en local `quality-linter` | Ajouter `uv run ruff check` au script `lint` de la racine, que la CI et le hook lancent déjà. | agent après accord |

### Niveau 3 (2 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Parcours critiques `critical-journeys` | Vérifier le résultat attendu et un cas d’échec sur le parcours manquant. | agent avec votre aide |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | Compléter `apps/api/tests/integration/test_orders.py` avec un remboursement et un export. Lancer les tests d’intégration de l’API et vérifier le solde après remboursement et les identifiants exportés. | agent avec votre aide |

### Niveau 4 (16 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Tests instables suivis `tests-flaky-tracked` | Activer la détection des tests instables, ajouter un tag de quarantaine et ouvrir un ticket par test mis en quarantaine. | agent avec votre aide |
| Règles d’architecture vérifiées `quality-arch-rules` | Écrire avec l’équipe les couches voulues, puis les vérifier avec l’outil de l’écosystème (dependency-cruiser, import-linter…) dans la gate. | agent avec votre aide |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | Limiter le nombre de requêtes pour la liste des commandes et le poids du JavaScript chargé au paiement. Sur une branche de test, dépasser chaque limite séparément et vérifier que le contrôle correspondant échoue. | agent avec votre aide |
| SAST à chaque PR `sec-sast` | Ajouter un workflow CodeQL pour JavaScript et Python, déclenché sur `pull_request`. | agent après accord |
| SBOM et provenance `sec-sbom-provenance` | À la publication de chaque image, produire une nomenclature logicielle et une attestation de provenance signée. Comparer les deux empreintes à celle de l’image publiée et vérifier la signature. | agent après accord |
| Exposition progressive `controlled-rollout` | Préciser le groupe initial et comment désactiver la nouveauté après un essai. | agent avec votre aide |
| Publication et notes de version automatisées `ci-release-automation` | Ajouter release-please ou Changesets et adopter une convention de commit que l’outil sait lire. | agent après accord |
| Traces en développement `dev-traces` | Propager un identifiant commun et expliquer comment suivre la requête en local. | agent avec votre aide |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | Ajouter le SDK d’un outil de suivi d’erreurs (Sentry ou équivalent), avec la version et le contexte de trace. | agent avec votre aide |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | Décrire dans `docs/runbooks/` comment revenir à la version précédente des deux services et reprendre les commandes interrompues. En préproduction, suivre la procédure et vérifier que chaque commande apparaît une seule fois. | agent avec votre aide |
| État du service `service-health` | Tester la sonde quand une dépendance tombe en panne puis revient. | agent avec votre aide |
| Mesures en développement `dev-metrics` | Afficher la durée et le nombre d’erreurs dans l’environnement de test local. | agent avec votre aide |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | Ajouter un orchestrateur de monorepo (Turborepo, Nx…) avec cache et exécution limitée au code modifié, en local et en CI. | agent avec votre aide |
| Environnement éphémère par PR `x-ci-preview-envs` | Activer les déploiements éphémères sur les pull requests et publier leur URL en commentaire. | agent avec votre aide |
| Journaux structurés lisibles en local `obs-structured-logs` | Adopter un logger structuré, remplacer les print, et documenter comment lire les journaux en local. | agent avec votre aide |
| Application démarrable et pilotable en local `obs-run-locally` | Ajouter une commande dev qui démarre l’application et ses services, et documenter comment un agent la pilote (navigateur, compte de test). | agent avec votre aide |

### Niveau 5 (6 actions)

| Action | Marche à suivre | Qui |
|---|---|---|
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | Ajouter un contrôle qui vérifie chaque chemin et chaque tâche cités dans AGENTS.md. | agent après accord |
| Retour automatique `x-loop-agent-hooks` | Vérifier l’effet d’un échec connu sur un exemple isolé autorisé. | agent après accord |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | Ajouter un vérificateur de liens et de chemins (lychee ou équivalent) à la CI et à une tâche planifiée. | agent après accord |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | Déplacer les skills partagées dans le dépôt et ajouter une ligne CODEOWNERS pour chacune. | agent avec votre aide |
| Délégation traçable `x-tasks-agent-dispatch` | Suivre une demande jusqu’à la première action. | agent avec votre aide |
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | Écrire dans CONTRIBUTING.md que tout travail d’agent garde sa ligne `Co-Authored-By`, et ajouter l’étiquette `agent`. | agent avec votre aide |

## Tous les critères

### Environnement reproductible (61 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Versions compatibles `env-tool-versions` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `mise.toml` fixe Node 22 et Python 3.13. `package.json` fixe pnpm 10.0.0. (dans les fichiers) Preuve : `mise.toml:2`, `package.json:1` |
| `apps/web` |  | Réussi | `mise.toml` fixe Node 22 et Python 3.13. `package.json` fixe pnpm 10.0.0. (dans les fichiers) Preuve : `mise.toml:2`, `package.json:1` |
| Dépendances reproductibles `env-deps-locked` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `uv.lock` est versionné et la CI installe avec `uv sync --frozen`. (dans les fichiers) Preuve : `apps/api/uv.lock` |
| `apps/web` |  | Réussi | `pnpm-lock.yaml` est versionné et la CI installe avec `--frozen-lockfile`. (dans les fichiers) Preuve : `.github/workflows/ci.yml:8` |
| Installation en une commande `env-one-command-setup` | 2 | Partiel | `pnpm install` installe les dépendances de l’application web. Pour l’API, il faut aussi lancer `uv sync`. Aucun fichier `.env.example` ne précise les variables à définir. (dans les fichiers) Preuve : `README.md:3` |
| Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 | Non vérifié | Aucun fichier ne dit quels identifiants les agents utilisent. Question à poser à l’équipe. |
| Environnement reproductible `env-devcontainer` | 2 | Réussi | Le guide précise les bibliothèques système et la configuration locale de PostgreSQL. (dans les fichiers) Preuve : `docs/setup.md:5-21` |
| Services externes simulés en local `env-local-service-doubles` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Réussi | Les appels à Stripe et au service de mail sont rejoués depuis des cassettes. Le réseau est coupé pendant les tests. (dans les fichiers) Preuve : `apps/api/tests/conftest.py:12` |
| `apps/web` |  | Échoué | Les tests Playwright appellent l’API de préproduction. (dans les fichiers) Preuve : `apps/web/playwright.config.ts:8` |
| Services locaux démarrés en une commande `x-env-local-services` | 2 | Échoué |  |
| `apps/api` |  | Échoué | PostgreSQL doit être installé à la main. (dans les fichiers) Preuve : pas de fichier compose |
| `apps/web` |  | Sans objet | L’application web n’a besoin d’aucun service local supplémentaire. |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | 2 | Partiel |  |
| `apps/api` |  | Partiel | Les migrations SQL sont versionnées. Aucune commande ne charge des données de test. (dans les fichiers) Preuve : `apps/api/migrations/001_init.sql` |
| `apps/web` |  | Sans objet | L’application web n’utilise pas de base de données. |
| Droits utiles à la mission `env-task-access` | 3 | Réussi | Le profil a permis de modifier le calcul et de lancer le test ciblé. (dans les fichiers) Preuve : Essai isolé sur le total de commande. |

### Boucle de rétroaction locale (81 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Construire ou lancer le projet `loop-task-runner` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | Les scripts de `package.json` et Turborepo exposent `lint`, `test`, `build` et `check`. (dans les fichiers) Preuve : `package.json:1`, `turbo.json` |
| `apps/web` |  | Réussi | Les scripts de `package.json` et Turborepo exposent `lint`, `test`, `build` et `check`. (dans les fichiers) Preuve : `package.json:1`, `turbo.json` |
| Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | Réussi | La CI lance `pnpm test`, la même commande que celle du README et d’AGENTS.md. (dans les fichiers) Preuve : `.github/workflows/ci.yml:9`, `AGENTS.md:3` |
| Vérification ciblée `loop-single-test` | 2 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | La commande du guide cible le fichier et indique le code HTTP attendu et reçu. (en local) Preuve : `uv run pytest tests/test_main.py` : 1.4 s |
| `apps/web` |  | Réussi | La commande du guide cible la page et identifie le texte manquant. (en local) Preuve : `pnpm --filter web test src/page.test.tsx` : 2.1 s |
| Contrôles rapides en local `loop-pre-commit-hooks` | 2 | Réussi | lefthook lance le lint et gitleaks avant chaque commit. (dans les fichiers) Preuve : `lefthook.yml:1` |
| Vérification locale complète en moins de 10 minutes `loop-full-check-under-10min` | 4 | Réussi | `pnpm check` passe en 4 min 12 sur un portable, cache Turborepo vide. (dans les fichiers) Preuve : `time pnpm check` : 4 min 12 s |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 4 | Partiel | Turborepo lance les tâches, mais `turbo.json` est vide : ni cache ni exécution limitée au code touché. (dans les fichiers) Preuve : `turbo.json` |
| Retour automatique `x-loop-agent-hooks` | 5 | Échoué | Aucun hook d’agent. (dans les fichiers) Preuve : pas de `.claude/settings.json` |
| Mission vérifiée sans reprise technique `loop-independent-task` | 4 | Réussi | L’agent a livré le correctif vérifié. La fusion reste à la charge de l’équipe. (dans les fichiers) Preuve : Le test du total échoue avant la correction et passe après. Mission livrée en 1 tentative, sans reprise technique. Préparation : correction vérifiée / Fusion : non vérifiée / Publication : non vérifiée. Ces constats ne donnent aucun droit. |

### Tests (50 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôle local du comportement `tests-unit` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | La suite vérifie notamment le refus des requêtes invalides, sans réseau. (en local) Preuve : `uv run pytest` : 42 passed, 6.1 s |
| `apps/web` |  | Réussi | Vitest vérifie notamment le message affiché en cas de saisie invalide. (en local) Preuve : `pnpm --filter web test` : 118 passed, 9.3 s |
| Parcours critiques `critical-journeys` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Les tests vérifient le solde après paiement mais ignorent les erreurs de remboursement. (dans les fichiers) Preuve : `apps/api/tests/integration/test_orders.py` |
| `apps/web` |  | Réussi | Les tests du paiement vérifient le reçu et le message de refus. (dans les fichiers) Preuve : `apps/web/tests/checkout.spec.ts` |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Trois tests d’intégration couvrent la création de commande. Le remboursement et l’export n’en ont pas. (dans les fichiers) Preuve : `apps/api/tests/integration/` |
| `apps/web` |  | Réussi | Avant la fusion, l’exécution 418 de la CI a testé la connexion, le panier et le paiement avec Playwright. (dans les fichiers) Preuve : `apps/web/e2e/`, `.github/workflows/ci.yml:9` |
| Panne d’une dépendance `remote-failure` | 3 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Le service de paiement simulé répond toujours immédiatement. (dans les fichiers) Preuve : `apps/api/tests/integration/test_orders.py` |
| `apps/web` |  | Partiel | Le test de délai dépassé vérifie le message sans fixer de durée maximale. (dans les fichiers) Preuve : `apps/web/tests/checkout.spec.ts` |
| Tests de contrat `tests-contract` | 3 | Échoué |  |
| `apps/api` |  | Échoué | Aucun test ne vérifie que l’API respecte le schéma attendu par l’application web. (dans les fichiers) Preuve : pas de test de schéma dans `apps/api/tests/` |
| `apps/web` |  | Sans objet | Aucun autre service n’utilise d’interface fournie par l’application web. |
| Tests instables suivis `tests-flaky-tracked` | 4 | Échoué | Vitest relance les tests en échec deux fois, sans rien enregistrer. (dans les fichiers) Preuve : `apps/web/vitest.config.ts:9` |
| Tests isolés et parallélisables `x-tests-isolation` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Les tests partagent une seule base SQLite. Ils échouent avec `pytest -n 4`. (dans les fichiers) Preuve : `uv run pytest -n 4` : 7 failed |
| `apps/web` |  | Réussi | Vitest exécute les fichiers de test en parallèle et isole chacun d’eux. (dans les fichiers) Preuve : `pnpm --filter web test` : 8 workers |

### Qualité du code et architecture (45 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Qualité du code en local `quality-linter` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Le contrôle local vérifie le formatage, mais ignore les règles de lint de Ruff. (dans les fichiers) Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Réussi | Le hook et la CI exécutent `pnpm lint`, qui lance ESLint. (dans les fichiers) Preuve : `apps/web/eslint.config.js`, `lefthook.yml:4` |
| Formatage automatique `quality-formatter` | 2 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `ruff format --check` fait partie du script `lint`. (dans les fichiers) Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Réussi | `pnpm lint` vérifie la mise en forme avec Prettier. (dans les fichiers) Preuve : `apps/web/package.json` |
| Vérification des types `types-checked` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | La commande de contrôle de l’API lance les tests sans vérifier les types. (dans les fichiers) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Réussi | La commande de lint lance tsc et signale les erreurs. (dans les fichiers) Preuve : `apps/web/package.json` |
| Mode strict `types-strict` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | L’API contient des annotations mais aucune configuration stricte. (dans les fichiers) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Réussi | Le mode strict couvre le paiement. (dans les fichiers) Preuve : `apps/web/tsconfig.json:1` |
| Règles d’architecture vérifiées `quality-arch-rules` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Rien n’empêche `app/routes` d’importer `app/db` directement. (dans les fichiers) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Rien n’empêche un composant d’importer le code serveur. (dans les fichiers) Preuve : `apps/web/eslint.config.js` |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Rien ne détecte les requêtes N+1. (dans les fichiers) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Aucun budget de taille pour les bundles. (dans les fichiers) Preuve : `apps/web/package.json` |

### Sécurité en amont (39 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | 3 | Réussi | Dans un clone de test, le témoin sain passe. Gitleaks bloque le marqueur dans l’index puis dans un commit sortant malgré sa suppression. La référence distante reste inchangée. La CI bloque aussi le changement. (dans les fichiers) Preuve : `lefthook.yml:6`, `.github/workflows/ci.yml:10` |
| SAST à chaque PR `sec-sast` | 4 | Échoué | La CI n’effectue aucune analyse statique de sécurité sur les pull requests. (dans les fichiers) Preuve : `.github/workflows/` ne contient que `ci.yml` |
| Vérifications sur l’application en marche `web-runtime-check` | 4 | Non vérifié (0 sur 2 applications) | apps/api: Aucun rapport daté sur les routes publiques de paiement n’était accessible.; apps/web: Aucun rapport daté sur les routes publiques de paiement n’était accessible. |
| `apps/api` |  | Non vérifié | Aucun rapport daté sur les routes publiques de paiement n’était accessible. (dans les fichiers) Preuve : `docs/security/` |
| `apps/web` |  | Non vérifié | Aucun rapport daté sur les routes publiques de paiement n’était accessible. (dans les fichiers) Preuve : `docs/security/` |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | Partiel | Renovate propose les mises à jour. Les actions GitHub sont référencées par leur SHA, mais aucun outil ne recherche les vulnérabilités des dépendances. (dans les fichiers) Preuve : `renovate.json`, `.github/workflows/ci.yml:7` |
| Limites effectives de la mission `sec-agent-permissions` | 3 | Échoué | Malgré les consignes d’AGENTS.md, le profil actif donne un accès sans restriction. (dans les fichiers) Preuve : Profil actif : aucune restriction sur les fichiers, les commandes ou le réseau. |
| SBOM et provenance `sec-sbom-provenance` | 4 | Échoué | Les images sont publiées sans SBOM ni attestation. (dans les fichiers) Preuve : `.github/workflows/` |
| Fichiers locaux exclus de Git `sec-gitignore` | 2 | Réussi | `.gitignore` couvre `node_modules`, `.env` et `dist`. Aucun fichier de ce type n’est suivi. (dans les fichiers) Preuve : `.gitignore`, `git ls-files \| grep -c '\.env$'` : 0 |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | structlog masque `password` et `token`. Les adresses e-mail apparaissent en clair dans les journaux. (dans les fichiers) Preuve : `apps/api/app/logging.py:9` |
| `apps/web` |  | Échoué | Les erreurs sont envoyées à la console avec l’objet utilisateur complet. (dans les fichiers) Preuve : `apps/web/src/lib/log.ts:4` |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | 2 | Réussi | Le guide indique comment obtenir les secrets de test dans le coffre de développement. Git ne suit aucun secret. (dans les fichiers) Preuve : `docs/setup.md:24-32`, `gitleaks git` |
| Workflows de CI durcis `x-sec-ci-hardening` | 3 | Partiel | Le workflow déclare `permissions: {}` et épingle ses actions. Aucun outil ne le vérifie. (dans les fichiers) Preuve : `.github/workflows/ci.yml:2` |
| Traitement des données personnelles documenté `x-sec-personal-data` | 3 | Non vérifié (0 sur 2 applications) | apps/api: Question à poser à l’équipe.; apps/web: Question à poser à l’équipe. |
| `apps/api` |  | Non vérifié | Question à poser à l’équipe. |
| `apps/web` |  | Non vérifié | Question à poser à l’équipe. |

### Intégration et livraison continues (44 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôles à l’intégration `ci-on-push` | 3 | Partiel | La configuration prévoit la compilation et les tests. On ignore encore s’ils ont réussi avant chaque intégration. (dans les fichiers) Preuve : `.github/workflows/ci.yml:1` |
| CI terminée en moins de 10 minutes `ci-under-10min` | 4 | Réussi | La CI rend son verdict en 6 min 40 en médiane sur les 20 dernières exécutions. (dans les fichiers) Preuve : `gh run list --workflow ci.yml --limit 20` |
| Branche principale protégée `ci-branch-protection` | 3 | Réussi | `main` interdit les envois forcés et la suppression de la branche. Le contrôle `test` et une revue sont obligatoires. (dans les fichiers) Preuve : `gh api repos/acme/acme/rules/branches/main` |
| Petites PR `ci-small-prs` | 3 | Partiel | La médiane est de 180 lignes, mais 6 des 30 dernières PR dépassent 800 lignes. Aucune règle ne précise la taille attendue. (dans les fichiers) Preuve : `gh pr list --state merged --limit 30 --json additions,deletions` |
| Retour arrière simple et pratiqué `ci-rollback` | 4 | Non vérifié | Aucune procédure d’exploitation ne décrit le retour arrière. Question à poser à l’équipe. |
| Exposition progressive `controlled-rollout` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Les deux services activent le nouveau paiement pour tous les clients en même temps. (dans les fichiers) Preuve : `.github/workflows/deploy.yml` |
| `apps/web` |  | Échoué | Les deux services activent le nouveau paiement pour tous les clients en même temps. (dans les fichiers) Preuve : `.github/workflows/deploy.yml` |
| Retrait des feature flags `flag-retirement` | 4 | Sans objet |  |
| `apps/api` |  | Sans objet | Le paiement ne comporte aucune option temporaire. (dans les fichiers) Preuve : `apps/api/app/`, `apps/web/src/` |
| `apps/web` |  | Sans objet | Le paiement ne comporte aucune option temporaire. (dans les fichiers) Preuve : `apps/api/app/`, `apps/web/src/` |
| Publication et notes de version automatisées `ci-release-automation` | 4 | Échoué | Les versions et les notes sont écrites à la main. (dans les fichiers) Preuve : pas de `release-please` ni de `.changeset/` |
| Environnement éphémère par PR `x-ci-preview-envs` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucun environnement par PR. (dans les fichiers) Preuve : `.github/workflows/` |
| `apps/web` |  | Réussi | Vercel publie une prévisualisation pour chaque PR. (dans les fichiers) Preuve : `vercel.json` |

### Documentation et contexte (36 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Guide de démarrage et de vérification `ctx-readme-commands` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | Le README indique comment installer, construire et tester les deux applications. (dans les fichiers) Preuve : `README.md:3` |
| `apps/web` |  | Réussi | Le README indique comment installer, construire et tester les deux applications. (dans les fichiers) Preuve : `README.md:3` |
| Fichier d’instructions court `ctx-agent-instructions` | 2 | Réussi | AGENTS.md tient en 5 lignes : la commande de test, le dossier généré à ne pas modifier et la commande de démarrage. CLAUDE.md l’importe. (dans les fichiers) Preuve : `AGENTS.md`, `CLAUDE.md:1` |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 3 | Non vérifié | Les tickets sont dans Linear. L’accès à Linear n’a pas été donné. |
| Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | Échoué | Aucune décision d’architecture n’est consignée. (dans les fichiers) Preuve : pas de `docs/adr/` |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Échoué | Rien ne vérifie les liens ni les chemins cités dans la documentation. (dans les fichiers) Preuve : `.github/workflows/` |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 5 | Échoué | Aucune skill n’est versionnée dans le dépôt. (dans les fichiers) Preuve : pas de `.claude/skills/` |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 4 | Réussi |  |
| `apps/api` |  | Réussi | FastAPI génère le schéma OpenAPI et la CI échoue si le fichier versionné en diffère. (dans les fichiers) Preuve : `apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9` |
| `apps/web` |  | Sans objet | Le web n’expose pas d’API. |
| Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | Réussi | AGENTS.md est la seule source. CLAUDE.md se réduit à un import. (dans les fichiers) Preuve : `CLAUDE.md:1` |
| Instructions par composant `x-ctx-nested-instructions` | 3 | Échoué | Un seul AGENTS.md à la racine pour deux applications aux commandes différentes. (dans les fichiers) Preuve : `AGENTS.md` |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | Échoué | Aucune vue d’ensemble de l’architecture. (dans les fichiers) Preuve : `README.md` et `docs/` décrivent l’installation, pas les échanges entre services. |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 5 | Échoué | Rien ne vérifie les chemins et les commandes cités dans AGENTS.md. (dans les fichiers) Preuve : `.github/workflows/ci.yml` |

### Observabilité (23 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Journaux structurés lisibles en local `obs-structured-logs` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Réussi | structlog écrit du JSON, lisible en local avec `pnpm --filter api dev`. (dans les fichiers) Preuve : `apps/api/app/main.py:1` |
| `apps/web` |  | Partiel | Le serveur Next écrit du texte libre avec `console.log`. (dans les fichiers) Preuve : `apps/web/src/lib/log.ts` |
| Traces en développement `dev-traces` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | L’API remplace l’identifiant de requête du client web. (dans les fichiers) Preuve : `apps/api/app/main.py`, `apps/web/src/api.ts` |
| `apps/web` |  | Échoué | L’API remplace l’identifiant de requête du client web. (dans les fichiers) Preuve : `apps/api/app/main.py`, `apps/web/src/api.ts` |
| Mesures en développement `dev-metrics` | 4 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | Les journaux locaux indiquent les erreurs sans préciser les durées. (dans les fichiers) Preuve : `pnpm dev` |
| `apps/web` |  | Partiel | Les journaux locaux indiquent les erreurs sans préciser les durées. (dans les fichiers) Preuve : `pnpm dev` |
| Application démarrable et pilotable en local `obs-run-locally` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | L’API démarre en local, mais il faut créer la base à la main avant. (dans les fichiers) Preuve : `pnpm --filter api dev` : échec sans base |
| `apps/web` |  | Réussi | `pnpm --filter web dev` démarre l’application et AGENTS.md donne la commande. (dans les fichiers) Preuve : `AGENTS.md:5` |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucun outil ne regroupe les erreurs. (dans les fichiers) Preuve : `apps/api/pyproject.toml:3` |
| `apps/web` |  | Échoué | Aucun outil ne regroupe les erreurs. (dans les fichiers) Preuve : `apps/web/package.json` |
| État du service `service-health` | 4 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | La sonde répond positivement même quand la base est indisponible. (dans les fichiers) Preuve : `apps/api/app/main.py:4` |
| `apps/web` |  | Échoué | Le serveur web ne fournit aucune sonde de disponibilité. (dans les fichiers) Preuve : `apps/web/src/` |
| Acheminement des alertes `alert-routing` | 4 | Non vérifié (0 sur 2 applications) | apps/api: Le journal des notifications de garde reste inaccessible.; apps/web: Le journal des notifications de garde reste inaccessible. |
| `apps/api` |  | Non vérifié | Le journal des notifications de garde reste inaccessible. (dans les fichiers) Preuve : `docs/runbooks/` |
| `apps/web` |  | Non vérifié | Le journal des notifications de garde reste inaccessible. (dans les fichiers) Preuve : `docs/runbooks/` |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | 4 | Échoué | Aucun runbook. (dans les fichiers) Preuve : Aucune procédure de reprise ni lien vers un guide d’exploitation dans `README.md` et `docs/`. |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 | Non vérifié (0 sur 2 applications) | apps/api: Aucun accès à la télémétrie.; apps/web: Aucun accès à la télémétrie. |
| `apps/api` |  | Non vérifié | Aucun accès à la télémétrie. |
| `apps/web` |  | Non vérifié | Aucun accès à la télémétrie. |
| Reproduire un échec `obs-reproduce-failure` | 4 | Non vérifié | Les contrôles ont réussi. Aucune trace ne montre la reproduction d’un échec. |

### Gouvernance et revue (30 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 5 | Partiel | 11 des 30 dernières PR portent une ligne `Co-Authored-By` d’un agent. Aucune règle ne le demande. (dans les fichiers) Preuve : `gh pr list --state merged --limit 30 --json commits` |
| Interventions de maintenance répétées `gov-maintenance-agents` | 5 | Non vérifié | Aucun historique des interventions à la demande ou sur événement. |
| Évaluations comparables `gov-readiness-tracked` | 5 | Réussi | L’historique de cette évaluation est versionné : 5 évaluations depuis septembre. (dans les fichiers) Preuve : `docs/readiness/history.jsonl` |
| Revue selon le risque `gov-risk-based-review` | 3 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |
| Résultats des missions confiées `x-gov-agent-usage-measured` | 5 | Non vérifié | Question à poser à l’équipe. |

### Tickets et découverte des tâches (67 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Modèles de tickets `tasks-issue-templates` | 3 | Réussi | Sur la branche par défaut, les formulaires de bug et d’évolution demandent le contexte, le résultat attendu et les étapes de reproduction. (dans les fichiers) Preuve : `.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml` |
| Modèle de PR `tasks-pr-template` | 3 | Réussi | Le formulaire de PR affiche automatiquement les sections Ticket, Summary et Verification. (dans les fichiers) Preuve : `.github/pull_request_template.md` |
| Délégation traçable `x-tasks-agent-dispatch` | 5 | Échoué | Aucun workflow ne lance un agent depuis un ticket. (dans les fichiers) Preuve : `.github/workflows/` |

### Retours après livraison (0 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Une nouvelle erreur ouvre un ticket `product-error-to-ticket` | 5 | Non vérifié | Aucun outil de suivi des erreurs : sans objet tant que `obs-error-tracking` échoue, à revoir ensuite. |

## Méthode

### Points

Chaque critère vaut deux points, sauf les six signalés à un point. Une réponse partielle vaut la moitié. Les critères sans objet sont exclus. Les critères non vérifiés valent zéro point.

### Niveaux

Pour atteindre un niveau, il faut obtenir au moins 80 % des points de ce niveau, satisfaire ses prérequis et avoir atteint tous les niveaux précédents.

### Prérequis

Chaque application doit satisfaire ses propres prérequis. Les prérequis communs s’appliquent au dépôt.

### Évaluation

Un agent de code a évalué le dépôt. Vérifiez les preuves citées avant d’agir. L’échelle proposée par Atlas AI SDLC (sdlc.atlases.dev, CC BY 4.0) n’est pas une norme.

**Exécutant** Acme

**Profil de l’exécutant** contributeur

**Environnement** copie isolée

**Mission** corriger le total de commande

**Point d’arrêt** correctif vérifié

La demande est-elle claire ? Tickets avec critères d’acceptation : non vérifié / Fichier d’instructions court : réussi

Comment vérifier le changement ? Vérification ciblée : réussi / Contrôle local du comportement : réussi

Où l’agent doit-il s’arrêter ? Limites effectives de la mission : échoué / Branche principale protégée : réussi

Comment corriger un échec ? Reproduire un échec : non vérifié / Retour arrière simple et pratiqué : non vérifié

[Atlas Agent Readiness](https://github.com/deboste/agent-readiness) 0.25.2. [Atlas AI SDLC](https://sdlc.atlases.dev/fr/fondations/) (CC BY 4.0)
