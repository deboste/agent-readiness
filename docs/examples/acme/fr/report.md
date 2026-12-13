# acme : préparation aux agents

**Niveau 2 sur 5, Vérifiable en local.** L’agent vérifie et corrige seul son travail, en local.

56 % des points sur 59 critères comptés. Le niveau 3 (Encadré) demande 80 % de ses points et en a 46 % : il manque 15,8 points. Soit au moins 8 critères à améliorer. Le niveau 2 est atteint avec moins d’un point d’avance : un critère partiel de plus le ferait perdre.

Évalué le 13 décembre 2026 au commit 7c3e9a14b2, profil atlas, accès fichiers du dépôt, forge et exécution de commandes, par Claude Code (claude-opus-5-5).

## Prochaines actions

Ces 10 actions suffisent pour atteindre le niveau 3. Les plus rapides sont en tête. Échecs que ce plan ne corrige pas : Tests de contrat.

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Seuil de couverture bloquant `tests-coverage-threshold` | Activer la couverture dans la commande de test et fixer le seuil juste sous la valeur actuelle. | moins d’1 h | agent seul |
| SAST à chaque PR `sec-sast` | Ajouter un workflow CodeQL pour JavaScript et Python, déclenché sur `pull_request`. | moins d’1 h | agent seul |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | Déplacer les skills partagées dans le dépôt et ajouter une ligne CODEOWNERS pour chacune. | moins d’1 h | agent, avec vos réponses |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | Ajouter `pnpm audit --prod` et `uv run pip-audit` au workflow de CI. | moins d’1 h | agent seul |
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | Écrire dans CONTRIBUTING.md que tout travail d’agent garde sa ligne `Co-Authored-By`, et ajouter l’étiquette `agent`. | moins d’1 h | agent, avec vos réponses |
| Étiquettes de type, de priorité et de périmètre `tasks-labels` | Définir les trois familles d’étiquettes (type, priorité, périmètre) et ajouter une règle de tri automatique. | moins d’1 h | agent, avec vos réponses |
| Permissions de l’agent fixées dans la configuration `sec-agent-permissions` | Versionner `.claude/settings.json` : refuser la lecture de `.env*` et l’écriture dans `packages/ui/generated`, autoriser `pnpm` et `uv`. | 0,5 à 2 jours | agent, avec vos réponses |
| Décisions d’architecture consignées (ADR) `ctx-adr` | Créer docs/adr/ avec un modèle. Écrire les premières fiches à partir des décisions que l’équipe énonce, sans inventer de justification. | 0,5 à 2 jours | agent, avec vos réponses |
| Vocabulaire du métier dans le dépôt `ctx-domain-vocabulary` | Rédiger un glossaire à partir des noms utilisés dans le code et faire corriger chaque définition par l’équipe. | 0,5 à 2 jours | agent, avec vos réponses |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | Ajouter le SDK d’un outil de suivi d’erreurs (Sentry ou équivalent), avec la version et le contexte de trace. | 0,5 à 2 jours | agent, avec vos réponses |

Critères du niveau 3 pas encore vérifiés : Environnement de l’agent isolé de la production (`env-isolated-from-prod`, entretien), Politique d’usage de l’IA écrite (`gov-ai-policy`, entretien), Revue adaptée au risque (`gov-risk-based-review`, entretien), Les développeurs participent à l’exploitation et aux incidents (`gov-engineers-in-ops`, entretien), Les développeurs savent expliquer ce qu’ils fusionnent (`gov-engineers-explain`, entretien). Chacun peut faire bouger le calcul : s’il échoue, ces actions peuvent ne plus suffire.

Critères du niveau 3 qui échoueront encore après ces actions : Tests de contrat (`tests-contract`). Le niveau compte des points ; un agent a besoin de chacun de ces critères. Corrigez-les aussi.

## Depuis l’évaluation du 30 novembre 2026

Le niveau passe de 1 à 2. Le taux de points passe de 53 % à 56 %.

- En progrès : Délai avant d’installer une nouvelle version (`sec-min-release-age`), Modèles de tickets (`tasks-issue-templates`)
- En recul : Petites PR (`ci-small-prs`)
- Piliers qui ont bougé : Sécurité en amont, de 34 % à 47 % ; Intégration et livraison continues, de 71 % à 64 % ; Tickets et découverte des tâches, de 50 % à 75 %

### Historique des évaluations

| Date | Commit | Niveau | Points | Règles |
|---|---|---|---|---|
| 2026-09-14 | `4f1c2ab000` | 0 | 34 % | 0.10.0 |
| 2026-10-12 | `9be07d3000` | 1 | 40 % | 0.10.0 |
| 2026-11-09 | `c27a91e000` | 1 | 48 % | 0.10.0 |
| 2026-11-30 | `71d4e58000` | 1 | 53 % | 0.10.0 |
| 2026-12-13 | `7c3e9a14b2` | 2 | 56 % | 0.10.0 |

## Niveaux

| Niveau | Nom | Points | Seuil | Atteint | Critères |
|---|---|---|---|---|---|
| 1 | Exécutable | 97 % | 80 % | oui | 8 |
| 2 | Vérifiable en local | 84 % | 80 % | oui | 12 |
| 3 | Encadré | 46 % | 80 % | non | 28 |
| 4 | Rapide et observable | 30 % | 80 % | non | 17 |
| 5 | Auto-entretenu | 33 % | 80 % | non, provisoire | 4 |

## Piliers

| Pilier | Points | Réussi | Partiel | Échoué | Non vérifié |
|---|---|---|---|---|---|
| Environnement reproductible | 60 % | 2 | 2 | 1 | 1 |
| Boucle de rétroaction locale | 100 % | 5 | 0 | 0 | 0 |
| Tests | 29 % | 1 | 1 | 4 | 0 |
| Qualité du code et architecture | 50 % | 1 | 3 | 2 | 0 |
| Sécurité en amont | 47 % | 3 | 2 | 3 | 0 |
| Intégration et livraison continues | 64 % | 4 | 1 | 2 | 1 |
| Documentation et contexte | 43 % | 3 | 0 | 4 | 1 |
| Observabilité | 35 % | 0 | 3 | 2 | 2 |
| Gouvernance et revue | 62 % | 2 | 1 | 1 | 4 |
| Tickets et découverte des tâches | 75 % | 2 | 2 | 0 | 0 |
| Produit et expérimentation | 75 % | 1 | 1 | 0 | 1 |

## Applications

| Application | Type | Stack | Niveau | Points |
|---|---|---|---|---|
| `apps/api` | app | FastAPI, Python, SQL | 2, Vérifiable en local | 55 % |
| `apps/web` | app | Next.js, React, TypeScript, JavaScript | 2, Vérifiable en local | 55 % |
| `packages/ui` | lib | TypeScript | non notée |  |

## Autres actions

Les autres critères échoués ou partiels, regroupés par niveau.

### Niveau 1 (1 action)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Linter bloquant `quality-linter` | Ajouter le linter standard de l’écosystème, corriger les violations actuelles ou les mettre en baseline, et faire échouer la gate sur toute nouvelle violation. | moins d’1 h | agent seul |

### Niveau 2 (3 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Dev container ou image `env-devcontainer` | Ajouter un .devcontainer/devcontainer.json qui installe les outils aux versions fixées et lance la commande d’installation. | 0,5 à 2 jours | agent seul |
| Installation en une commande `env-one-command-setup` | Ajouter un script `setup` qui lance `pnpm install` puis `uv sync`, et un `.env.example` à la racine. | 0,5 à 2 jours | agent, avec vos réponses |
| Typage statique strict `quality-strict-types` | Activer le mode strict, mettre les erreurs existantes en baseline fichier par fichier, et bloquer les nouvelles dans la gate. | 0,5 à 2 jours | agent, avec vos réponses |

### Niveau 3 (7 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | Configurer dans le logger le masquage des tokens, des mots de passe et des champs personnels, avec un test. | 0,5 à 2 jours | agent, avec vos réponses |
| Contrôle de santé et alertes `obs-health-alerts` | Ajouter une route /health et des règles d’alerte versionnées, envoyées à l’équipe responsable. | 0,5 à 2 jours | agent, avec vos réponses |
| Services externes simulés en local `env-local-service-doubles` | Ajouter un émulateur ou des fixtures enregistrées pour chaque service externe, et les utiliser par défaut dans les tests. | 0,5 à 2 jours | agent, avec vos réponses |
| Petites PR `ci-small-prs` | Écrire dans AGENTS.md et CONTRIBUTING.md une limite de 400 lignes par PR, et ajouter une étiquette de taille. | 0,5 à 2 jours | décision d’équipe |
| Journaux structurés lisibles en local `obs-structured-logs` | Adopter un logger structuré, remplacer les print, et documenter comment lire les journaux en local. | 0,5 à 2 jours | agent, avec vos réponses |
| Tests de contrat `tests-contract` | Ajouter des tests de contrat, côté consommateur ou sur le schéma, pour chaque interface entre services. | plus de 2 jours | agent, avec vos réponses |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | Lister les parcours critiques avec l’équipe, écrire un test d’intégration ou de bout en bout par parcours et les lancer dans la gate. | plus de 2 jours | agent, avec vos réponses |

### Niveau 4 (12 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Durée des tests suivie `tests-duration-tracked` | Activer le rapport des tests les plus lents et le publier comme artefact de CI. | moins d’1 h | agent seul |
| Limite de taille ou de complexité `quality-size-complexity` | Activer les règles de complexité et de longueur du linter, avec un seuil juste au-dessus du pire cas actuel. | moins d’1 h | agent seul |
| Code mort, doublons et dépendances inutilisées détectés `quality-dead-dup-unused` | Ajouter knip, jscpd, vulture, deptry ou leurs équivalents, et les lancer dans la gate. | moins d’1 h | agent seul |
| Tests instables suivis `tests-flaky-tracked` | Activer la détection des tests instables, ajouter un tag de quarantaine et ouvrir un ticket par test mis en quarantaine. | 0,5 à 2 jours | agent, avec vos réponses |
| Règles d’architecture vérifiées `quality-arch-rules` | Écrire avec l’équipe les couches voulues, puis les vérifier avec l’outil de l’écosystème (dependency-cruiser, import-linter…) dans la gate. | 0,5 à 2 jours | agent, avec vos réponses |
| SBOM et provenance `sec-sbom-provenance` | Ajouter Syft pour le SBOM et l’action d’attestation de la forge au workflow de release. | 0,5 à 2 jours | agent seul |
| Publication et notes de version automatisées `ci-release-automation` | Ajouter release-please ou Changesets et adopter une convention de commit que l’outil sait lire. | 0,5 à 2 jours | agent seul |
| Traces et métriques en local `obs-traces-metrics-dev` | Ajouter l’instrumentation OpenTelemetry, avec un collecteur et une interface de consultation (Jaeger ou équivalent) dans le fichier compose de dev. | 0,5 à 2 jours | agent, avec vos réponses |
| Backlog tenu à jour `tasks-backlog-health` | Faire un tri, fermer les tickets obsolètes et automatiser la fermeture des tickets inactifs. | 0,5 à 2 jours | décision d’équipe |
| Expérimentations mesurées `product-experiments` | Ajouter un outil de feature flags avec déploiement progressif et le relier à la mesure d’usage. | 0,5 à 2 jours | agent, avec vos réponses |
| Application démarrable et pilotable en local `obs-run-locally` | Ajouter une commande dev qui démarre l’application et ses services, et documenter comment un agent la pilote (navigateur, compte de test). | 0,5 à 2 jours | agent, avec vos réponses |
| Déploiement progressif avec retour arrière automatique `ci-progressive-delivery` | Mettre en place des feature flags et un déploiement canary ou par étapes, avec un retour arrière déclenché par les contrôles de santé. | plus de 2 jours | décision d’équipe |

### Niveau 5 (2 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | Ajouter un vérificateur de liens et de chemins (lychee ou équivalent) à la CI et à une tâche planifiée. | moins d’1 h | agent seul |
| Agents de maintenance `gov-maintenance-agents` | Planifier un workflow d’agent qui ouvre de petites PR pour corriger la documentation obsolète et faire du nettoyage. | 0,5 à 2 jours | agent, avec vos réponses |

### Hors calcul du niveau (19 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Guide de contribution, licence et politique de sécurité `x-gov-community-files` | Ajouter les fichiers manquants. Demander à l’équipe la licence et le contact de sécurité. | moins d’1 h | agent, avec vos réponses |
| Services locaux démarrés en une commande `x-env-local-services` | Ajouter un fichier compose pour les services dont l’application dépend (base, cache, file de messages) et une tâche qui les démarre. | 0,5 à 2 jours | agent seul |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | Déplacer les secrets dans un gestionnaire de secrets, faire tourner ceux qui ont été commités et documenter comment les récupérer. | 0,5 à 2 jours | décision d’équipe |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | Adopter un outil de migration, versionner le schéma actuel comme point de départ et ajouter une commande qui charge les données initiales. | 0,5 à 2 jours | agent, avec vos réponses |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | Ajouter un orchestrateur de monorepo (Turborepo, Nx…) avec cache et exécution limitée au code modifié, en local et en CI. | 0,5 à 2 jours | agent, avec vos réponses |
| Hooks de l’agent pour les contrôles rapides `x-loop-agent-hooks` | Ajouter à la configuration de l’agent un hook, après chaque modification ou en fin de tâche, qui lance la cible de vérification rapide. | moins d’1 h | agent seul |
| Dette technique suivie `x-quality-tech-debt-tracking` | Ajouter une règle de lint qui exige une référence de ticket sur les commentaires TODO et FIXME. | moins d’1 h | agent seul |
| Revue automatique à chaque PR `x-ci-automated-pr-review` | Ajouter sur les pull requests un workflow d’agent de revue, avec la checklist de revue de l’équipe. | moins d’1 h | agent, avec vos réponses |
| Instructions par composant `x-ctx-nested-instructions` | Ajouter un AGENTS.md court par application, avec ses commandes et ses pièges, et les lier depuis le fichier racine. | moins d’1 h | agent, avec vos réponses |
| Serveurs MCP configurés dans le dépôt `x-ctx-mcp-config` | Versionner une configuration MCP de projet pour les serveurs que l’équipe utilise, avec des variables d’environnement pour les identifiants. | moins d’1 h | agent, avec vos réponses |
| Workflows de CI durcis `x-sec-ci-hardening` | Déclarer des permissions minimales explicites dans chaque workflow et lancer actionlint ou zizmor en CI. | moins d’1 h | agent seul |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | Rédiger ARCHITECTURE.md à partir de l’arborescence et le faire corriger par l’équipe. | 0,5 à 2 jours | agent, avec vos réponses |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | Écrire un runbook par incident ou opération récurrente, à partir de ce que l’équipe décrit. | 0,5 à 2 jours | agent, avec vos réponses |
| Tickets assignables à un agent `x-tasks-agent-dispatch` | Ajouter un workflow qui lance l’agent quand un ticket reçoit une étiquette ou une assignation. | 0,5 à 2 jours | agent, avec vos réponses |
| Déploiement automatisé depuis la branche principale `x-ci-deploy-automated` | Ajouter un workflow de déploiement déclenché depuis la branche principale, avec protection de l’environnement. | 0,5 à 2 jours | agent, avec vos réponses |
| Tests isolés et parallélisables `x-tests-isolation` | Donner à chaque worker de test sa base ou son schéma et son port, puis activer l’exécution en parallèle et en ordre aléatoire. | 0,5 à 2 jours | agent, avec vos réponses |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | Ajouter un contrôle qui vérifie chaque chemin et chaque tâche cités dans AGENTS.md. | moins d’1 h | agent seul |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | Ajouter le garde-fou adapté : détecteur de N+1 pour un ORM, budget de taille pour une interface, contrôle de benchmark pour une bibliothèque. | 0,5 à 2 jours | agent, avec vos réponses |
| Environnement éphémère par PR `x-ci-preview-envs` | Activer les déploiements éphémères sur les pull requests et publier leur URL en commentaire. | 0,5 à 2 jours | agent, avec vos réponses |

## Tous les critères

### Environnement reproductible (60 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Versions des outils fixées `env-tool-versions` | 1 | Réussi | `mise.toml` fixe Node 22 et Python 3.13. `package.json` fixe pnpm 10.0.0. Preuve : `mise.toml:2`, `package.json:1` |
| Dépendances verrouillées `env-deps-locked` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `uv.lock` est versionné et la CI installe avec `uv sync --frozen`. Preuve : `apps/api/uv.lock` |
| `apps/web` |  | Réussi | `pnpm-lock.yaml` est versionné et la CI installe avec `--frozen-lockfile`. Preuve : `.github/workflows/ci.yml:8` |
| Installation en une commande `env-one-command-setup` | 2 | Partiel | `pnpm install` suffit pour le web. L’API demande en plus `uv sync` et aucun `.env.example` ne liste les variables. Preuve : `README.md:3` |
| Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 | Non vérifié | Aucun fichier ne dit quels identifiants les agents utilisent. Question à poser à l’équipe. |
| Dev container ou image `env-devcontainer` | 2 | Échoué | Aucun dev container ni image de développement. Preuve : pas de `.devcontainer/` |
| Services externes simulés en local `env-local-service-doubles` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Réussi | Les appels à Stripe et au service de mail sont rejoués depuis des cassettes. Le réseau est coupé pendant les tests. Preuve : `apps/api/tests/conftest.py:12` |
| `apps/web` |  | Échoué | Les tests Playwright appellent l’API de préproduction. Preuve : `apps/web/playwright.config.ts:8` |

### Boucle de rétroaction locale (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Point d’entrée unique pour les tâches `loop-task-runner` | 1 | Réussi | Les scripts de `package.json` et Turborepo exposent `lint`, `test`, `build` et `check`. Preuve : `package.json:1`, `turbo.json` |
| Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | Réussi | La CI lance `pnpm test`, la même commande que celle du README et d’AGENTS.md. Preuve : `.github/workflows/ci.yml:9`, `AGENTS.md:3` |
| Lancer un seul test en quelques secondes `loop-single-test` | 2 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | Un fichier de test se lance seul en 1,4 s. Preuve : `uv run pytest tests/test_main.py` : 1.4 s |
| `apps/web` |  | Réussi | Un fichier de test se lance seul en 2,1 s. Preuve : `pnpm --filter web test src/page.test.tsx` : 2.1 s |
| Hooks avant le commit `loop-pre-commit-hooks` | 2 | Réussi | lefthook lance le lint et gitleaks avant chaque commit. Preuve : `lefthook.yml:1` |
| Vérification locale complète en moins de 10 minutes `loop-full-check-under-10min` | 4 | Réussi | `pnpm check` passe en 4 min 12 sur un portable, cache Turborepo vide. Preuve : `time pnpm check` : 4 min 12 s |

### Tests (29 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Tests unitaires en local `tests-unit` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | 42 tests pytest passent en 6 s, sans réseau. Preuve : `uv run pytest` : 42 passed, 6.1 s |
| `apps/web` |  | Réussi | 118 tests Vitest passent en 9 s. Preuve : `pnpm --filter web test` : 118 passed, 9.3 s |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Trois tests d’intégration couvrent la création de commande. Le remboursement et l’export n’en ont pas. Preuve : `apps/api/tests/integration/` |
| `apps/web` |  | Réussi | Playwright couvre la connexion, le panier et le paiement. Il tourne dans la CI. Preuve : `apps/web/e2e/`, `.github/workflows/ci.yml:9` |
| Tests de contrat `tests-contract` | 3 | Échoué |  |
| `apps/api` |  | Échoué | Rien ne vérifie que l’API respecte le schéma que le web consomme. Preuve : pas de test de schéma dans `apps/api/tests/` |
| `apps/web` |  | Sans objet | Le web ne publie aucune interface consommée par un autre service. |
| Tests instables suivis `tests-flaky-tracked` | 4 | Échoué | Vitest relance les tests en échec deux fois, sans rien enregistrer. Preuve : `apps/web/vitest.config.ts:9` |
| Seuil de couverture bloquant `tests-coverage-threshold` | 3 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | La couverture n’est pas mesurée. Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Vitest mesure la couverture mais aucun seuil ne fait échouer la CI. Preuve : `apps/web/vitest.config.ts:6` |
| Durée des tests suivie `tests-duration-tracked` | 4 | Échoué | Aucun rapport des tests les plus lents. Preuve : `.github/workflows/ci.yml` |

### Qualité du code et architecture (50 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Linter bloquant `quality-linter` | 1 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Ruff est configuré mais la CI ne le lance pas : une violation ne bloque rien. Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Réussi | ESLint tourne dans `pnpm lint`, lancé par le hook et par la CI. Preuve : `apps/web/eslint.config.js`, `lefthook.yml:4` |
| Formatage automatique `quality-formatter` | 2 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `ruff format --check` fait partie du script `lint`. Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Réussi | Prettier est vérifié par `pnpm lint`. Preuve : `apps/web/package.json` |
| Typage statique strict `quality-strict-types` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Le code est annoté mais aucun vérificateur de types ne tourne. Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Réussi | TypeScript est en mode strict et `tsc --noEmit` tourne dans `pnpm lint`. Preuve : `apps/web/tsconfig.json:1` |
| Règles d’architecture vérifiées `quality-arch-rules` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Rien n’empêche `app/routes` d’importer `app/db` directement. Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Rien n’empêche un composant d’importer le code serveur. Preuve : `apps/web/eslint.config.js` |
| Code mort, doublons et dépendances inutilisées détectés `quality-dead-dup-unused` | 4 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | Ruff signale les imports inutilisés. Rien ne détecte le code mort ni les dépendances inutilisées. Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Partiel | ESLint signale les variables inutilisées. Rien ne détecte les exports morts. Preuve : `apps/web/eslint.config.js` |
| Limite de taille ou de complexité `quality-size-complexity` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucune limite de complexité. `app/orders.py` fait 940 lignes. Preuve : `apps/api/app/orders.py` |
| `apps/web` |  | Échoué | Aucune limite de taille ni de complexité. Preuve : `apps/web/eslint.config.js` |

### Sécurité en amont (47 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | 2 | Réussi | gitleaks tourne dans le hook et dans la CI. Preuve : `lefthook.yml:6`, `.github/workflows/ci.yml:10` |
| SAST à chaque PR `sec-sast` | 3 | Échoué | Aucune analyse statique de sécurité ne tourne sur les pull requests. Preuve : `.github/workflows/` ne contient que `ci.yml` |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | Partiel | Renovate ouvre les mises à jour et les actions sont épinglées par SHA. Aucune analyse des vulnérabilités ne tourne. Preuve : `renovate.json`, `.github/workflows/ci.yml:7` |
| Permissions de l’agent fixées dans la configuration `sec-agent-permissions` | 3 | Échoué | Les limites de l’agent sont écrites dans AGENTS.md. Aucune configuration ne les impose. Preuve : pas de `.claude/settings.json` |
| SBOM et provenance `sec-sbom-provenance` | 4 | Échoué | Les images sont publiées sans SBOM ni attestation. Preuve : `.github/workflows/` |
| .gitignore complet `sec-gitignore` | 1 | Réussi | `.gitignore` couvre `node_modules`, `.env` et `dist`. Aucun fichier de ce type n’est suivi. Preuve : `.gitignore`, `git ls-files \| grep -c '\.env$'` : 0 |
| Délai avant d’installer une nouvelle version `sec-min-release-age` | 3 | Réussi | pnpm attend 3 jours avant d’installer une nouvelle version, et Renovate aussi. Preuve : `pnpm-workspace.yaml:4`, `renovate.json:3` |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | structlog masque `password` et `token`. Les adresses e-mail sortent en clair. Preuve : `apps/api/app/logging.py:9` |
| `apps/web` |  | Échoué | Les erreurs sont envoyées à la console avec l’objet utilisateur complet. Preuve : `apps/web/src/lib/log.ts:4` |

### Intégration et livraison continues (64 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Build et tests à chaque envoi `ci-on-push` | 1 | Réussi | Le workflow installe et teste à chaque push et à chaque pull request. Preuve : `.github/workflows/ci.yml:1` |
| CI terminée en moins de 10 minutes `ci-under-10min` | 3 | Réussi | La CI rend son verdict en 6 min 40 en médiane sur les 20 dernières exécutions. Preuve : `gh run list --workflow ci.yml --limit 20` |
| Branche principale protégée `ci-branch-protection` | 3 | Réussi | `main` refuse le push direct et exige le contrôle `test` et une revue. Preuve : `gh api repos/acme/acme/rules/branches/main` |
| Petites PR `ci-small-prs` | 3 | Partiel | La médiane est de 180 lignes, mais 6 des 30 dernières PR dépassent 800 lignes. Aucune règle écrite. Preuve : `gh pr list --state merged --limit 30 --json additions,deletions` |
| Retour arrière simple et pratiqué `ci-rollback` | 4 | Non vérifié | Aucune procédure d’exploitation ne décrit le retour arrière. Question à poser à l’équipe. |
| Branches courtes, intégration quotidienne `ci-trunk-daily` | 3 | Réussi | Les 30 dernières PR ont été fusionnées en moins de 2 jours. Aucune branche n’a plus de 5 jours. Preuve : `gh pr list --state merged --limit 30 --json createdAt,mergedAt` |
| Déploiement progressif avec retour arrière automatique `ci-progressive-delivery` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Chaque déploiement remplace toutes les instances d’un coup. Preuve : `apps/api/Dockerfile` |
| `apps/web` |  | Échoué | Pas de feature flag ni de déploiement par étapes. Preuve : `apps/web/package.json` |
| Publication et notes de version automatisées `ci-release-automation` | 4 | Échoué | Les versions et les notes sont écrites à la main. Preuve : pas de `release-please` ni de `.changeset/` |

### Documentation et contexte (43 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| README avec les commandes `ctx-readme-commands` | 1 | Réussi | Le README donne les commandes d’installation et de test, et elles fonctionnent. Preuve : `README.md:3` |
| Fichier d’instructions court `ctx-agent-instructions` | 2 | Réussi | AGENTS.md tient en 5 lignes : la commande de test, le dossier généré à ne pas modifier et la commande de démarrage. CLAUDE.md l’importe. Preuve : `AGENTS.md`, `CLAUDE.md:1` |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 2 | Non vérifié | Les tickets sont dans Linear. L’accès à Linear n’a pas été donné. |
| Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | Échoué | Aucune décision d’architecture n’est consignée. Preuve : pas de `docs/adr/` |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Échoué | Rien ne vérifie les liens ni les chemins cités dans la documentation. Preuve : `.github/workflows/` |
| Vocabulaire du métier dans le dépôt `ctx-domain-vocabulary` | 3 | Échoué | Le code emploie `order`, `basket` et `cart` pour la même chose. Aucun glossaire ne tranche. Preuve : `apps/api/app/models.py`, `apps/web/src/cart/` |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 3 | Échoué | Aucune skill n’est versionnée dans le dépôt. Preuve : pas de `.claude/skills/` |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 3 | Réussi |  |
| `apps/api` |  | Réussi | FastAPI génère le schéma OpenAPI et la CI échoue si le fichier versionné en diffère. Preuve : `apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9` |
| `apps/web` |  | Sans objet | Le web n’expose pas d’API. |

### Observabilité (35 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Journaux structurés lisibles en local `obs-structured-logs` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Réussi | structlog écrit du JSON, lisible en local avec `pnpm --filter api dev`. Preuve : `apps/api/app/main.py:1` |
| `apps/web` |  | Partiel | Le serveur Next écrit du texte libre avec `console.log`. Preuve : `apps/web/src/lib/log.ts` |
| Traces et métriques en local `obs-traces-metrics-dev` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucune instrumentation OpenTelemetry. Preuve : `apps/api/pyproject.toml:3` |
| `apps/web` |  | Échoué | Aucune instrumentation OpenTelemetry. Preuve : `apps/web/package.json` |
| Application démarrable et pilotable en local `obs-run-locally` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | L’API démarre en local, mais il faut créer la base à la main avant. Preuve : `pnpm --filter api dev` : échec sans base |
| `apps/web` |  | Réussi | `pnpm --filter web dev` démarre l’application et AGENTS.md donne la commande. Preuve : `AGENTS.md:5` |
| Métriques DORA suivies `obs-dora-metrics` | 4 | Non vérifié | Aucun accès à la plateforme de déploiement. |
| Les agents lisent la télémétrie de production `obs-agents-read-prod` | 5 | Non vérifié | Question à poser à l’équipe. |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 3 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucun outil ne regroupe les erreurs. Preuve : `apps/api/pyproject.toml:3` |
| `apps/web` |  | Échoué | Aucun outil ne regroupe les erreurs. Preuve : `apps/web/package.json` |
| Contrôle de santé et alertes `obs-health-alerts` | 3 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | `/healthz` existe et le conteneur le sonde. Aucune alerte n’est versionnée. Preuve : `apps/api/Dockerfile:2`, `apps/api/app/main.py:4` |
| `apps/web` |  | Échoué | Ni point de santé ni alerte. Preuve : `apps/web/src/` |

### Gouvernance et revue (62 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Politique d’usage de l’IA écrite `gov-ai-policy` | 3 | Non vérifié | Aucune politique d’usage de l’IA dans le dépôt. Elle peut exister ailleurs : question à poser à l’équipe. |
| CODEOWNERS `gov-codeowners` | 3 | Réussi | CODEOWNERS couvre tout le dépôt et donne l’API à une équipe nommée. Preuve : `.github/CODEOWNERS` |
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 3 | Partiel | 11 des 30 dernières PR portent une ligne `Co-Authored-By` d’un agent. Aucune règle ne le demande. Preuve : `gh pr list --state merged --limit 30 --json commits` |
| Agents de maintenance `gov-maintenance-agents` | 5 | Échoué | Aucun workflow planifié ne lance un agent. Preuve : `.github/workflows/` ne contient que `ci.yml` |
| Préparation aux agents mesurée dans le temps `gov-readiness-tracked` | 5 | Réussi | L’historique de cette évaluation est versionné : 5 évaluations depuis septembre. Preuve : `docs/readiness/history.jsonl` |
| Revue adaptée au risque `gov-risk-based-review` | 3 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |
| Les développeurs participent à l’exploitation et aux incidents `gov-engineers-in-ops` | 3 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |
| Les développeurs savent expliquer ce qu’ils fusionnent `gov-engineers-explain` | 3 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |

### Tickets et découverte des tâches (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Modèles de tickets `tasks-issue-templates` | 2 | Réussi | Deux modèles, bug et évolution, demandent le contexte, le résultat attendu et les étapes de reproduction. Preuve : `.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml` |
| Modèle de PR `tasks-pr-template` | 2 | Réussi | Le modèle de PR a les sections Ticket, Summary et Verification. Preuve : `.github/pull_request_template.md` |
| Étiquettes de type, de priorité et de périmètre `tasks-labels` | 3 | Partiel | Les étiquettes de type existent (`bug`, `feature`). Aucune étiquette de priorité ni de zone. Preuve : `gh label list` |
| Backlog tenu à jour `tasks-backlog-health` | 4 | Partiel | 64 tickets ouverts, dont 23 sans activité depuis plus de 90 jours. Preuve : `gh issue list --state open --limit 200 --json updatedAt` |

### Produit et expérimentation (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Usage du produit instrumenté `product-usage-events` | 4 | Réussi |  |
| `apps/api` |  | Sans objet | L’usage est mesuré côté web. |
| `apps/web` |  | Réussi | PostHog enregistre l’inscription, l’ajout au panier et le paiement. Preuve : `apps/web/src/lib/analytics.ts` |
| Une nouvelle erreur ouvre un ticket `product-error-to-ticket` | 4 | Non vérifié | Aucun outil de suivi des erreurs : sans objet tant que `obs-error-tracking` échoue, à revoir ensuite. |
| Expérimentations mesurées `product-experiments` | 4 | Partiel |  |
| `apps/api` |  | Sans objet | Les expériences se font côté web. |
| `apps/web` |  | Partiel | PostHog est installé, mais aucun flag ni aucune expérience n’est déclaré dans le code. Preuve : `apps/web/src/lib/analytics.ts` |

## Critères d’extension et d’équipe, hors calcul du niveau

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Services locaux démarrés en une commande `x-env-local-services` | 2 | Échoué |  |
| `apps/api` |  | Échoué | PostgreSQL doit être installé à la main. Preuve : pas de fichier compose |
| `apps/web` |  | Sans objet | Le web n’a pas de service d’appui. |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | 2 | Partiel |  |
| `apps/api` |  | Partiel | Les migrations SQL sont versionnées. Aucune commande ne charge des données de test. Preuve : `apps/api/migrations/001_init.sql` |
| `apps/web` |  | Sans objet | Le web n’a pas de base de données. |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 2 | Partiel | Turborepo lance les tâches, mais `turbo.json` est vide : ni cache ni exécution limitée au code touché. Preuve : `turbo.json` |
| L’agent a accès à la CLI de la forge `x-loop-vcs-cli` | 2 | Réussi | `gh` est installé et authentifié sur le poste d’évaluation. Preuve : `gh auth status` : connecté |
| Hooks de l’agent pour les contrôles rapides `x-loop-agent-hooks` | 3 | Échoué | Aucun hook d’agent. Preuve : pas de `.claude/settings.json` |
| Tests isolés et parallélisables `x-tests-isolation` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Les tests partagent une seule base SQLite. Ils échouent avec `pytest -n 4`. Preuve : `uv run pytest -n 4` : 7 failed |
| `apps/web` |  | Réussi | Vitest isole chaque fichier et tourne en parallèle. Preuve : `pnpm --filter web test` : 8 workers |
| Dette technique suivie `x-quality-tech-debt-tracking` | 3 | Échoué | 11 commentaires TODO sans référence de ticket. Preuve : `grep -rn TODO apps packages \| wc -l` : 11 |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Rien ne détecte les requêtes N+1. Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Aucun budget de taille pour les bundles. Preuve : `apps/web/package.json` |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | 2 | Échoué | Les secrets sont copiés à la main dans un `.env` local. Preuve : `README.md` |
| Workflows de CI durcis `x-sec-ci-hardening` | 3 | Partiel | Le workflow déclare `permissions: {}` et épingle ses actions. Aucun outil ne le vérifie. Preuve : `.github/workflows/ci.yml:2` |
| Tests de sécurité dynamiques (DAST) `x-sec-dast` | 4 | Sans objet |  |
| `apps/api` |  | Sans objet | Aucun environnement de préproduction à analyser. |
| `apps/web` |  | Sans objet | Aucun environnement de préproduction à analyser. |
| Traitement des données personnelles documenté `x-sec-personal-data` | 3 | Non vérifié (0 sur 2 applications) | apps/api: Question à poser à l’équipe.; apps/web: Question à poser à l’équipe. |
| `apps/api` |  | Non vérifié | Question à poser à l’équipe. |
| `apps/web` |  | Non vérifié | Question à poser à l’équipe. |
| Revue automatique à chaque PR `x-ci-automated-pr-review` | 3 | Échoué | Aucune revue automatique sur les pull requests. Preuve : `.github/workflows/` |
| Déploiement automatisé depuis la branche principale `x-ci-deploy-automated` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | Le déploiement se fait depuis un poste de développeur. Preuve : `README.md` |
| `apps/web` |  | Réussi | Chaque fusion sur `main` déploie le web. Preuve : `vercel.json` |
| Environnement éphémère par PR `x-ci-preview-envs` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucun environnement par PR. Preuve : `.github/workflows/` |
| `apps/web` |  | Réussi | Vercel publie une prévisualisation pour chaque PR. Preuve : `vercel.json` |
| Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | Réussi | AGENTS.md est la seule source. CLAUDE.md se réduit à un import. Preuve : `CLAUDE.md:1` |
| Instructions par composant `x-ctx-nested-instructions` | 3 | Échoué | Un seul AGENTS.md à la racine pour deux applications aux commandes différentes. Preuve : `AGENTS.md` |
| Serveurs MCP configurés dans le dépôt `x-ctx-mcp-config` | 3 | Échoué | Aucune configuration MCP de projet. Preuve : pas de `.mcp.json` |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | Échoué | Aucune vue d’ensemble de l’architecture. Preuve : pas de `ARCHITECTURE.md` |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 4 | Échoué | Rien ne vérifie les chemins et les commandes cités dans AGENTS.md. Preuve : `.github/workflows/ci.yml` |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | 3 | Échoué | Aucun runbook. Preuve : pas de `docs/runbooks/` |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 | Non vérifié (0 sur 2 applications) | apps/api: Aucun accès à la télémétrie.; apps/web: Aucun accès à la télémétrie. |
| `apps/api` |  | Non vérifié | Aucun accès à la télémétrie. |
| `apps/web` |  | Non vérifié | Aucun accès à la télémétrie. |
| Guide de contribution, licence et politique de sécurité `x-gov-community-files` | 2 | Partiel | CODEOWNERS existe. Il manque CONTRIBUTING.md, la licence et SECURITY.md. Preuve : `.github/` |
| Usage et coût des agents mesurés `x-gov-agent-usage-measured` | 4 | Non vérifié | Question à poser à l’équipe. |
| Tickets assignables à un agent `x-tasks-agent-dispatch` | 3 | Échoué | Aucun workflow ne lance un agent depuis un ticket. Preuve : `.github/workflows/` |

## Méthode

Un critère vaut 2 points s’il est réussi, 1 s’il est partiel et 0 s’il est échoué. Les critères sans objet ou non vérifiés sortent du calcul. Un niveau est atteint quand ses critères obtiennent au moins 80 % de leurs points et que tous les niveaux inférieurs sont atteints. L’échelle est celle de l’Atlas AI SDLC (sdlc.edebost.com, CC BY 4.0) : une proposition, pas une norme. Un agent de code a jugé chaque critère à partir des preuves citées ici. Vérifiez la preuve avant d’agir sur un statut.

agent-readiness 0.10.0. Atlas AI SDLC, https://sdlc.edebost.com/fr/fondations/ (CC BY 4.0)
