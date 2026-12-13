# acme : préparation aux agents

**Niveau 2 sur 5, Vérifiable en local.** L’agent isole un test et vérifie sa correction avant de partager le code.

55 % des points sur 59 critères comptés. Le niveau 3 (Encadré) demande 80 % de ses points et en a 50 % : il manque 9 points. Soit au moins 5 critères à améliorer. Prérequis : Contrôles à l’intégration. Le niveau 2 est atteint avec moins d’un point d’avance : un critère partiel de plus le ferait perdre.

Évalué le 13 décembre 2026 au commit 7c3e9a14b2, profil atlas, accès fichiers du dépôt, forge et exécution de commandes, par Claude Code (claude-opus-5-5). Atlas v2.

Le contrôle du comportement et le test ciblé ont été exécutés en local.

Avant de déléguer, vérifiez les écarts de sécurité signalés.

## Prochaines actions

Un plan possible pour le niveau 3 : 5 actions. Seuls les prérequis sont obligatoires. Vous pouvez remplacer les options par d’autres corrections qui rapportent assez de points à ce niveau. Ce plan suppose la réussite complète des critères retenus. Réévaluez après chaque modification.

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Prérequis : Contrôles à l’intégration `ci-on-push` | Sur les 20 derniers changements intégrés, vérifier que les contrôles obligatoires ont réussi avant chaque intégration, en CI ou en local. La configuration seule ne justifie pas de modifier la CI. | moins d’1 h | vérifier les preuves d’abord |
| Option pour atteindre le seuil : Permissions de l’agent fixées dans la configuration `sec-agent-permissions` | Versionner `.claude/settings.json` : refuser la lecture de `.env*` et l’écriture dans `packages/ui/generated`, autoriser `pnpm` et `uv`. | 0,5 à 2 jours | agent avec votre aide |
| Option pour atteindre le seuil : Décisions d’architecture consignées (ADR) `ctx-adr` | Créer docs/adr/ avec un modèle. Écrire les premières fiches à partir des décisions que l’équipe énonce, sans inventer de justification. | repère : 0,5 à 2 jours | agent avec votre aide |
| Option pour atteindre le seuil : Vocabulaire du métier dans le dépôt `ctx-domain-vocabulary` | Rédiger un glossaire à partir des noms utilisés dans le code et faire corriger chaque définition par l’équipe. | repère : 0,5 à 2 jours | agent avec votre aide |
| Option pour atteindre le seuil : Tests de contrat `tests-contract` | Ajouter des tests de contrat, côté consommateur ou sur le schéma, pour chaque interface entre services. | repère : plus de 2 jours | agent avec votre aide |

Critères du niveau 3 pas encore vérifiés : Environnement de l’agent isolé de la production (`env-isolated-from-prod`, entretien), Tickets avec critères d’acceptation (`ctx-ticket-acceptance`, outils externes), Politique d’usage de l’IA écrite (`gov-ai-policy`, entretien), Revue adaptée au risque (`gov-risk-based-review`, entretien), Les développeurs savent expliquer ce qu’ils fusionnent (`gov-engineers-explain`, entretien). Chacun peut faire bouger le calcul : s’il échoue, ces actions peuvent ne plus suffire.

## Priorités du projet

Pour décider quoi déléguer, examinez d’abord ces risques et ces obstacles, quel que soit leur niveau.

- **Réduire le risque** : Permissions de l’agent fixées dans la configuration `sec-agent-permissions`. Versionner `.claude/settings.json` : refuser la lecture de `.env*` et l’écriture dans `packages/ui/generated`, autoriser `pnpm` et `uv`.
- **Réduire le risque** : SAST à chaque PR `sec-sast`. Ajouter un workflow CodeQL pour JavaScript et Python, déclenché sur `pull_request`.
- **Gagner en autonomie** : Contrôles à l’intégration `ci-on-push`. Sur les 20 derniers changements intégrés, vérifier que les contrôles obligatoires ont réussi avant chaque intégration, en CI ou en local. La configuration seule ne justifie pas de modifier la CI.

Demandez à votre agent d’expliquer un point, de vérifier les preuves, de proposer une correction sur une branche ou de préparer des tickets. Choisissez le périmètre avant toute modification ou publication.

## Depuis l’évaluation du 30 novembre 2026

Le niveau reste à 2. Le taux de points passe de 52 % à 55 %.

- En progrès : Délai avant d’installer une nouvelle version (`sec-min-release-age`), Modèles de tickets (`tasks-issue-templates`)
- En recul : Petites PR (`ci-small-prs`)
- Piliers qui ont bougé : Sécurité en amont, de 34 % à 47 % ; Intégration et livraison continues, de 64 % à 57 % ; Tickets et découverte des tâches, de 50 % à 75 %

### Historique des évaluations

| Date | Commit | Niveau | Points | Règles |
|---|---|---|---|---|
| 2026-09-14 | `4f1c2ab000` | 0 | 33 % | 0.12.0 |
| 2026-10-12 | `9be07d3000` | 1 | 39 % | 0.12.0 |
| 2026-11-09 | `c27a91e000` | 1 | 47 % | 0.12.0 |
| 2026-11-30 | `71d4e58000` | 2 | 52 % | 0.12.0 |
| 2026-12-13 | `7c3e9a14b2` | 2 | 55 % | 0.12.0 |

## Niveaux

| Niveau | Nom | Points | Seuil | Atteint | Critères |
|---|---|---|---|---|---|
| 1 | Exécutable (8 sur pièces, 2 en local) | 100 % | 80 % | oui | 5 |
| 2 | Vérifiable en local (12 sur pièces, 2 en local) | 80 % | 80 % | oui | 10 |
| 3 | Encadré (18 sur pièces, 5 sans confirmation) | 50 % | 80 % | non, provisoire | 20 |
| 4 | Rapide et observable (28 sur pièces, 1 sans confirmation) | 38 % | 80 % | non | 20 |
| 5 | Auto-entretenu (11 sur pièces, 4 sans confirmation) | 45 % | 80 % | non, provisoire | 14 |

## Piliers

| Pilier | Points | Réussi | Partiel | Échoué | Non vérifié |
|---|---|---|---|---|---|
| Environnement reproductible | 60 % | 2 | 2 | 1 | 1 |
| Boucle de rétroaction locale | 100 % | 5 | 0 | 0 | 0 |
| Tests | 29 % | 1 | 1 | 4 | 0 |
| Qualité du code et architecture | 50 % | 1 | 3 | 2 | 0 |
| Sécurité en amont | 47 % | 3 | 2 | 3 | 0 |
| Intégration et livraison continues | 57 % | 3 | 2 | 2 | 1 |
| Documentation et contexte | 43 % | 3 | 0 | 4 | 1 |
| Observabilité | 35 % | 0 | 3 | 2 | 2 |
| Gouvernance et revue | 62 % | 2 | 1 | 1 | 4 |
| Tickets et découverte des tâches | 75 % | 2 | 2 | 0 | 0 |
| Produit et expérimentation | 75 % | 1 | 1 | 0 | 1 |

## Applications

| Application | Type | Stack | Niveau | Points |
|---|---|---|---|---|
| `apps/api` | app | FastAPI, Python, SQL | 1, Exécutable | 54 % |
| `apps/web` | app | Next.js, React, TypeScript, JavaScript | 2, Vérifiable en local | 54 % |
| `packages/ui` | lib | TypeScript | non notée |  |

## Autres actions

Les autres critères échoués ou partiels, regroupés par niveau.

### Niveau 2 (4 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Qualité du code en local `quality-linter` | Rendre les contrôles accessibles en local et signaler les violations par un code d’échec. | repère : moins d’1 h | agent après accord |
| Environnement reproductible `env-devcontainer` | Préciser les prérequis système manquants et la procédure sur un poste vierge. | repère : 0,5 à 2 jours | agent après accord |
| Installation en une commande `env-one-command-setup` | Ajouter un script `setup` qui lance `pnpm install` puis `uv sync`, et un `.env.example` à la racine. | repère : 0,5 à 2 jours | agent avec votre aide |
| Typage statique strict `quality-strict-types` | Activer le mode strict, mettre les erreurs existantes en baseline fichier par fichier, et bloquer les nouvelles dans la gate. | repère : 0,5 à 2 jours | agent avec votre aide |

### Niveau 3 (6 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | Ajouter `pnpm audit --prod` et `uv run pip-audit` au workflow de CI. | repère : moins d’1 h | agent après accord |
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | Écrire dans CONTRIBUTING.md que tout travail d’agent garde sa ligne `Co-Authored-By`, et ajouter l’étiquette `agent`. | repère : moins d’1 h | agent avec votre aide |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | Configurer dans le logger le masquage des tokens, des mots de passe et des champs personnels, avec un test. | repère : 0,5 à 2 jours | agent avec votre aide |
| Services externes simulés en local `env-local-service-doubles` | Ajouter un émulateur ou des fixtures enregistrées pour chaque service externe, et les utiliser par défaut dans les tests. | repère : 0,5 à 2 jours | agent avec votre aide |
| Petites PR `ci-small-prs` | Écrire dans AGENTS.md et CONTRIBUTING.md une limite de 400 lignes par PR, et ajouter une étiquette de taille. | à estimer avec l’équipe | équipe ou administrateur |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | Lister les parcours critiques avec l’équipe, écrire un test d’intégration ou de bout en bout par parcours et les lancer dans la gate. | repère : plus de 2 jours | agent avec votre aide |

### Niveau 4 (14 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Durée des tests suivie `tests-duration-tracked` | Activer le rapport des tests les plus lents et le publier comme artefact de CI. | repère : moins d’1 h | agent après accord |
| Seuil de couverture bloquant `tests-coverage-threshold` | Activer la couverture dans la commande de test et fixer le seuil juste sous la valeur actuelle. | repère : moins d’1 h | agent après accord |
| Limite de taille ou de complexité `quality-size-complexity` | Activer les règles de complexité et de longueur du linter, avec un seuil juste au-dessus du pire cas actuel. | repère : moins d’1 h | agent après accord |
| SAST à chaque PR `sec-sast` | Ajouter un workflow CodeQL pour JavaScript et Python, déclenché sur `pull_request`. | repère : moins d’1 h | agent après accord |
| Code mort, doublons et dépendances inutilisées détectés `quality-dead-dup-unused` | Ajouter knip, jscpd, vulture, deptry ou leurs équivalents, et les lancer dans la gate. | repère : moins d’1 h | agent après accord |
| Tests instables suivis `tests-flaky-tracked` | Activer la détection des tests instables, ajouter un tag de quarantaine et ouvrir un ticket par test mis en quarantaine. | repère : 0,5 à 2 jours | agent avec votre aide |
| Règles d’architecture vérifiées `quality-arch-rules` | Écrire avec l’équipe les couches voulues, puis les vérifier avec l’outil de l’écosystème (dependency-cruiser, import-linter…) dans la gate. | repère : 0,5 à 2 jours | agent avec votre aide |
| SBOM et provenance `sec-sbom-provenance` | Ajouter Syft pour le SBOM et l’action d’attestation de la forge au workflow de release. | repère : 0,5 à 2 jours | agent après accord |
| Publication et notes de version automatisées `ci-release-automation` | Ajouter release-please ou Changesets et adopter une convention de commit que l’outil sait lire. | repère : 0,5 à 2 jours | agent après accord |
| Traces et métriques en local `obs-traces-metrics-dev` | Ajouter l’instrumentation OpenTelemetry, avec un collecteur et une interface de consultation (Jaeger ou équivalent) dans le fichier compose de dev. | repère : 0,5 à 2 jours | agent avec votre aide |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | Ajouter le SDK d’un outil de suivi d’erreurs (Sentry ou équivalent), avec la version et le contexte de trace. | repère : 0,5 à 2 jours | agent avec votre aide |
| Contrôle de santé et alertes `obs-health-alerts` | Ajouter une route /health et des règles d’alerte versionnées, envoyées à l’équipe responsable. | repère : 0,5 à 2 jours | agent avec votre aide |
| Journaux structurés lisibles en local `obs-structured-logs` | Adopter un logger structuré, remplacer les print, et documenter comment lire les journaux en local. | repère : 0,5 à 2 jours | agent avec votre aide |
| Application démarrable et pilotable en local `obs-run-locally` | Ajouter une commande dev qui démarre l’application et ses services, et documenter comment un agent la pilote (navigateur, compte de test). | repère : 0,5 à 2 jours | agent avec votre aide |

### Niveau 5 (7 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Agents de maintenance `gov-maintenance-agents` | Planifier un workflow d’agent qui ouvre de petites PR pour corriger la documentation obsolète et faire du nettoyage. | repère : 0,5 à 2 jours | agent avec votre aide |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | Ajouter un vérificateur de liens et de chemins (lychee ou équivalent) à la CI et à une tâche planifiée. | repère : moins d’1 h | agent après accord |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | Déplacer les skills partagées dans le dépôt et ajouter une ligne CODEOWNERS pour chacune. | repère : moins d’1 h | agent avec votre aide |
| Étiquettes de type, de priorité et de périmètre `tasks-labels` | Définir les trois familles d’étiquettes (type, priorité, périmètre) et ajouter une règle de tri automatique. | repère : moins d’1 h | agent avec votre aide |
| Backlog tenu à jour `tasks-backlog-health` | Faire un tri, fermer les tickets obsolètes et automatiser la fermeture des tickets inactifs. | à estimer avec l’équipe | équipe ou administrateur |
| Expérimentations mesurées `product-experiments` | Ajouter un outil de feature flags avec déploiement progressif et le relier à la mesure d’usage. | repère : 0,5 à 2 jours | agent avec votre aide |
| Déploiement progressif avec retour arrière automatique `ci-progressive-delivery` | Mettre en place des feature flags et un déploiement canary ou par étapes, avec un retour arrière déclenché par les contrôles de santé. | à estimer avec l’équipe | équipe ou administrateur |

### Hors calcul du niveau (19 actions)

| Action | Quoi faire | Effort | Qui |
|---|---|---|---|
| Guide de contribution, licence et politique de sécurité `x-gov-community-files` | Ajouter les fichiers manquants. Demander à l’équipe la licence et le contact de sécurité. | repère : moins d’1 h | agent avec votre aide |
| Services locaux démarrés en une commande `x-env-local-services` | Ajouter un fichier compose pour les services dont l’application dépend (base, cache, file de messages) et une tâche qui les démarre. | repère : 0,5 à 2 jours | agent après accord |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | Déplacer les secrets dans un gestionnaire de secrets, faire tourner ceux qui ont été commités et documenter comment les récupérer. | à estimer avec l’équipe | équipe ou administrateur |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | Adopter un outil de migration, versionner le schéma actuel comme point de départ et ajouter une commande qui charge les données initiales. | repère : 0,5 à 2 jours | agent avec votre aide |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | Ajouter un orchestrateur de monorepo (Turborepo, Nx…) avec cache et exécution limitée au code modifié, en local et en CI. | repère : 0,5 à 2 jours | agent avec votre aide |
| Hooks de l’agent pour les contrôles rapides `x-loop-agent-hooks` | Ajouter à la configuration de l’agent un hook, après chaque modification ou en fin de tâche, qui lance la cible de vérification rapide. | repère : moins d’1 h | agent après accord |
| Dette technique suivie `x-quality-tech-debt-tracking` | Ajouter une règle de lint qui exige une référence de ticket sur les commentaires TODO et FIXME. | repère : moins d’1 h | agent après accord |
| Revue automatique à chaque PR `x-ci-automated-pr-review` | Ajouter sur les pull requests un workflow d’agent de revue, avec la checklist de revue de l’équipe. | repère : moins d’1 h | agent avec votre aide |
| Instructions par composant `x-ctx-nested-instructions` | Ajouter un AGENTS.md court par application, avec ses commandes et ses pièges, et les lier depuis le fichier racine. | repère : moins d’1 h | agent avec votre aide |
| Serveurs MCP configurés dans le dépôt `x-ctx-mcp-config` | Versionner une configuration MCP de projet pour les serveurs que l’équipe utilise, avec des variables d’environnement pour les identifiants. | repère : moins d’1 h | agent avec votre aide |
| Workflows de CI durcis `x-sec-ci-hardening` | Déclarer des permissions minimales explicites dans chaque workflow et lancer actionlint ou zizmor en CI. | repère : moins d’1 h | agent après accord |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | Rédiger ARCHITECTURE.md à partir de l’arborescence et le faire corriger par l’équipe. | repère : 0,5 à 2 jours | agent avec votre aide |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | Écrire un runbook par incident ou opération récurrente, à partir de ce que l’équipe décrit. | repère : 0,5 à 2 jours | agent avec votre aide |
| Tickets assignables à un agent `x-tasks-agent-dispatch` | Ajouter un workflow qui lance l’agent quand un ticket reçoit une étiquette ou une assignation. | repère : 0,5 à 2 jours | agent avec votre aide |
| Déploiement automatisé depuis la branche principale `x-ci-deploy-automated` | Ajouter un workflow de déploiement déclenché depuis la branche principale, avec protection de l’environnement. | repère : 0,5 à 2 jours | agent avec votre aide |
| Tests isolés et parallélisables `x-tests-isolation` | Donner à chaque worker de test sa base ou son schéma et son port, puis activer l’exécution en parallèle et en ordre aléatoire. | repère : 0,5 à 2 jours | agent avec votre aide |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | Ajouter un contrôle qui vérifie chaque chemin et chaque tâche cités dans AGENTS.md. | repère : moins d’1 h | agent après accord |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | Ajouter le garde-fou adapté : détecteur de N+1 pour un ORM, budget de taille pour une interface, contrôle de benchmark pour une bibliothèque. | repère : 0,5 à 2 jours | agent avec votre aide |
| Environnement éphémère par PR `x-ci-preview-envs` | Activer les déploiements éphémères sur les pull requests et publier leur URL en commentaire. | repère : 0,5 à 2 jours | agent avec votre aide |

## Tous les critères

### Environnement reproductible (60 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Versions compatibles `env-tool-versions` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `mise.toml` fixe Node 22 et Python 3.13. `package.json` fixe pnpm 10.0.0. (sur pièces) Preuve : `mise.toml:2`, `package.json:1` |
| `apps/web` |  | Réussi | `mise.toml` fixe Node 22 et Python 3.13. `package.json` fixe pnpm 10.0.0. (sur pièces) Preuve : `mise.toml:2`, `package.json:1` |
| Dépendances reproductibles `env-deps-locked` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `uv.lock` est versionné et la CI installe avec `uv sync --frozen`. (sur pièces) Preuve : `apps/api/uv.lock` |
| `apps/web` |  | Réussi | `pnpm-lock.yaml` est versionné et la CI installe avec `--frozen-lockfile`. (sur pièces) Preuve : `.github/workflows/ci.yml:8` |
| Installation en une commande `env-one-command-setup` | 2 | Partiel | `pnpm install` suffit pour le web. L’API demande en plus `uv sync` et aucun `.env.example` ne liste les variables. (sur pièces) Preuve : `README.md:3` |
| Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 | Non vérifié | Aucun fichier ne dit quels identifiants les agents utilisent. Question à poser à l’équipe. |
| Environnement reproductible `env-devcontainer` | 2 | Échoué | Aucun dev container ni image de développement. (sur pièces) Preuve : pas de `.devcontainer/` |
| Services externes simulés en local `env-local-service-doubles` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Réussi | Les appels à Stripe et au service de mail sont rejoués depuis des cassettes. Le réseau est coupé pendant les tests. (sur pièces) Preuve : `apps/api/tests/conftest.py:12` |
| `apps/web` |  | Échoué | Les tests Playwright appellent l’API de préproduction. (sur pièces) Preuve : `apps/web/playwright.config.ts:8` |

### Boucle de rétroaction locale (100 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Construire ou lancer le projet `loop-task-runner` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | Les scripts de `package.json` et Turborepo exposent `lint`, `test`, `build` et `check`. (sur pièces) Preuve : `package.json:1`, `turbo.json` |
| `apps/web` |  | Réussi | Les scripts de `package.json` et Turborepo exposent `lint`, `test`, `build` et `check`. (sur pièces) Preuve : `package.json:1`, `turbo.json` |
| Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | Réussi | La CI lance `pnpm test`, la même commande que celle du README et d’AGENTS.md. (sur pièces) Preuve : `.github/workflows/ci.yml:9`, `AGENTS.md:3` |
| Vérification ciblée `loop-single-test` | 2 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | La commande du guide cible le fichier et indique le code HTTP attendu et reçu. (en local) Preuve : `uv run pytest tests/test_main.py` : 1.4 s |
| `apps/web` |  | Réussi | La commande du guide cible la page et identifie le texte manquant. (en local) Preuve : `pnpm --filter web test src/page.test.tsx` : 2.1 s |
| Contrôles rapides en local `loop-pre-commit-hooks` | 2 | Réussi | lefthook lance le lint et gitleaks avant chaque commit. (sur pièces) Preuve : `lefthook.yml:1` |
| Vérification locale complète en moins de 10 minutes `loop-full-check-under-10min` | 4 | Réussi | `pnpm check` passe en 4 min 12 sur un portable, cache Turborepo vide. (sur pièces) Preuve : `time pnpm check` : 4 min 12 s |

### Tests (29 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôle local du comportement `tests-unit` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | La suite vérifie notamment le refus des requêtes invalides, sans réseau. (en local) Preuve : `uv run pytest` : 42 passed, 6.1 s |
| `apps/web` |  | Réussi | Vitest vérifie notamment le message affiché en cas de saisie invalide. (en local) Preuve : `pnpm --filter web test` : 118 passed, 9.3 s |
| Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Trois tests d’intégration couvrent la création de commande. Le remboursement et l’export n’en ont pas. (sur pièces) Preuve : `apps/api/tests/integration/` |
| `apps/web` |  | Réussi | Playwright couvre la connexion, le panier et le paiement. Il tourne dans la CI. (sur pièces) Preuve : `apps/web/e2e/`, `.github/workflows/ci.yml:9` |
| Tests de contrat `tests-contract` | 3 | Échoué |  |
| `apps/api` |  | Échoué | Rien ne vérifie que l’API respecte le schéma que le web consomme. (sur pièces) Preuve : pas de test de schéma dans `apps/api/tests/` |
| `apps/web` |  | Sans objet | Le web ne publie aucune interface consommée par un autre service. |
| Tests instables suivis `tests-flaky-tracked` | 4 | Échoué | Vitest relance les tests en échec deux fois, sans rien enregistrer. (sur pièces) Preuve : `apps/web/vitest.config.ts:9` |
| Seuil de couverture bloquant `tests-coverage-threshold` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | La couverture n’est pas mesurée. (sur pièces) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Vitest mesure la couverture mais aucun seuil ne fait échouer la CI. (sur pièces) Preuve : `apps/web/vitest.config.ts:6` |
| Durée des tests suivie `tests-duration-tracked` | 4 | Échoué | Aucun rapport des tests les plus lents. (sur pièces) Preuve : `.github/workflows/ci.yml` |

### Qualité du code et architecture (50 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Qualité du code en local `quality-linter` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Le contrôle local vérifie le formatage, mais ignore les règles de lint de Ruff. (sur pièces) Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Réussi | ESLint tourne dans `pnpm lint`, lancé par le hook et par la CI. (sur pièces) Preuve : `apps/web/eslint.config.js`, `lefthook.yml:4` |
| Formatage automatique `quality-formatter` | 2 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | `ruff format --check` fait partie du script `lint`. (sur pièces) Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Réussi | Prettier est vérifié par `pnpm lint`. (sur pièces) Preuve : `apps/web/package.json` |
| Typage statique strict `quality-strict-types` | 2 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Le code est annoté mais aucun vérificateur de types ne tourne. (sur pièces) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Réussi | TypeScript est en mode strict et `tsc --noEmit` tourne dans `pnpm lint`. (sur pièces) Preuve : `apps/web/tsconfig.json:1` |
| Règles d’architecture vérifiées `quality-arch-rules` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Rien n’empêche `app/routes` d’importer `app/db` directement. (sur pièces) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Rien n’empêche un composant d’importer le code serveur. (sur pièces) Preuve : `apps/web/eslint.config.js` |
| Code mort, doublons et dépendances inutilisées détectés `quality-dead-dup-unused` | 4 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | Ruff signale les imports inutilisés. Rien ne détecte le code mort ni les dépendances inutilisées. (sur pièces) Preuve : `apps/api/pyproject.toml:5` |
| `apps/web` |  | Partiel | ESLint signale les variables inutilisées. Rien ne détecte les exports morts. (sur pièces) Preuve : `apps/web/eslint.config.js` |
| Limite de taille ou de complexité `quality-size-complexity` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucune limite de complexité. `app/orders.py` fait 940 lignes. (sur pièces) Preuve : `apps/api/app/orders.py` |
| `apps/web` |  | Échoué | Aucune limite de taille ni de complexité. (sur pièces) Preuve : `apps/web/eslint.config.js` |

### Sécurité en amont (47 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Détection des secrets avant le commit `sec-secret-scanning` | 3 | Réussi | gitleaks tourne dans le hook et dans la CI. (sur pièces) Preuve : `lefthook.yml:6`, `.github/workflows/ci.yml:10` |
| SAST à chaque PR `sec-sast` | 4 | Échoué | Aucune analyse statique de sécurité ne tourne sur les pull requests. (sur pièces) Preuve : `.github/workflows/` ne contient que `ci.yml` |
| Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | Partiel | Renovate ouvre les mises à jour et les actions sont épinglées par SHA. Aucune analyse des vulnérabilités ne tourne. (sur pièces) Preuve : `renovate.json`, `.github/workflows/ci.yml:7` |
| Permissions de l’agent fixées dans la configuration `sec-agent-permissions` | 3 | Échoué | Les limites de l’agent sont écrites dans AGENTS.md. Aucune configuration ne les impose. (sur pièces) Preuve : pas de `.claude/settings.json` |
| SBOM et provenance `sec-sbom-provenance` | 4 | Échoué | Les images sont publiées sans SBOM ni attestation. (sur pièces) Preuve : `.github/workflows/` |
| Fichiers locaux exclus de Git `sec-gitignore` | 2 | Réussi | `.gitignore` couvre `node_modules`, `.env` et `dist`. Aucun fichier de ce type n’est suivi. (sur pièces) Preuve : `.gitignore`, `git ls-files \| grep -c '\.env$'` : 0 |
| Délai avant d’installer une nouvelle version `sec-min-release-age` | 4 | Réussi | pnpm attend 3 jours avant d’installer une nouvelle version, et Renovate aussi. (sur pièces) Preuve : `pnpm-workspace.yaml:4`, `renovate.json:3` |
| Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | structlog masque `password` et `token`. Les adresses e-mail sortent en clair. (sur pièces) Preuve : `apps/api/app/logging.py:9` |
| `apps/web` |  | Échoué | Les erreurs sont envoyées à la console avec l’objet utilisateur complet. (sur pièces) Preuve : `apps/web/src/lib/log.ts:4` |

### Intégration et livraison continues (57 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Contrôles à l’intégration `ci-on-push` | 3 | Partiel | La configuration prévoit la compilation et les tests. On ignore encore s’ils ont réussi avant chaque intégration. (sur pièces) Preuve : `.github/workflows/ci.yml:1` |
| CI terminée en moins de 10 minutes `ci-under-10min` | 4 | Réussi | La CI rend son verdict en 6 min 40 en médiane sur les 20 dernières exécutions. (sur pièces) Preuve : `gh run list --workflow ci.yml --limit 20` |
| Branche principale protégée `ci-branch-protection` | 3 | Réussi | `main` refuse le push direct et exige le contrôle `test` et une revue. (sur pièces) Preuve : `gh api repos/acme/acme/rules/branches/main` |
| Petites PR `ci-small-prs` | 3 | Partiel | La médiane est de 180 lignes, mais 6 des 30 dernières PR dépassent 800 lignes. Aucune règle écrite. (sur pièces) Preuve : `gh pr list --state merged --limit 30 --json additions,deletions` |
| Retour arrière simple et pratiqué `ci-rollback` | 4 | Non vérifié | Aucune procédure d’exploitation ne décrit le retour arrière. Question à poser à l’équipe. |
| Branches courtes, intégration quotidienne `ci-trunk-daily` | 4 | Réussi | Les 30 dernières PR ont été fusionnées en moins de 2 jours. Aucune branche n’a plus de 5 jours. (sur pièces) Preuve : `gh pr list --state merged --limit 30 --json createdAt,mergedAt` |
| Déploiement progressif avec retour arrière automatique `ci-progressive-delivery` | 5 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Chaque déploiement remplace toutes les instances d’un coup. (sur pièces) Preuve : `apps/api/Dockerfile` |
| `apps/web` |  | Échoué | Pas de feature flag ni de déploiement par étapes. (sur pièces) Preuve : `apps/web/package.json` |
| Publication et notes de version automatisées `ci-release-automation` | 4 | Échoué | Les versions et les notes sont écrites à la main. (sur pièces) Preuve : pas de `release-please` ni de `.changeset/` |

### Documentation et contexte (43 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Guide de démarrage et de vérification `ctx-readme-commands` | 1 | Réussi (2 sur 2 applications) |  |
| `apps/api` |  | Réussi | Le README indique comment installer, construire et tester les deux applications. (sur pièces) Preuve : `README.md:3` |
| `apps/web` |  | Réussi | Le README indique comment installer, construire et tester les deux applications. (sur pièces) Preuve : `README.md:3` |
| Fichier d’instructions court `ctx-agent-instructions` | 2 | Réussi | AGENTS.md tient en 5 lignes : la commande de test, le dossier généré à ne pas modifier et la commande de démarrage. CLAUDE.md l’importe. (sur pièces) Preuve : `AGENTS.md`, `CLAUDE.md:1` |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 3 | Non vérifié | Les tickets sont dans Linear. L’accès à Linear n’a pas été donné. |
| Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | Échoué | Aucune décision d’architecture n’est consignée. (sur pièces) Preuve : pas de `docs/adr/` |
| Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Échoué | Rien ne vérifie les liens ni les chemins cités dans la documentation. (sur pièces) Preuve : `.github/workflows/` |
| Vocabulaire du métier dans le dépôt `ctx-domain-vocabulary` | 3 | Échoué | Le code emploie `order`, `basket` et `cart` pour la même chose. Aucun glossaire ne tranche. (sur pièces) Preuve : `apps/api/app/models.py`, `apps/web/src/cart/` |
| Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 5 | Échoué | Aucune skill n’est versionnée dans le dépôt. (sur pièces) Preuve : pas de `.claude/skills/` |
| Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 4 | Réussi |  |
| `apps/api` |  | Réussi | FastAPI génère le schéma OpenAPI et la CI échoue si le fichier versionné en diffère. (sur pièces) Preuve : `apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9` |
| `apps/web` |  | Sans objet | Le web n’expose pas d’API. |

### Observabilité (35 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Journaux structurés lisibles en local `obs-structured-logs` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Réussi | structlog écrit du JSON, lisible en local avec `pnpm --filter api dev`. (sur pièces) Preuve : `apps/api/app/main.py:1` |
| `apps/web` |  | Partiel | Le serveur Next écrit du texte libre avec `console.log`. (sur pièces) Preuve : `apps/web/src/lib/log.ts` |
| Traces et métriques en local `obs-traces-metrics-dev` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucune instrumentation OpenTelemetry. (sur pièces) Preuve : `apps/api/pyproject.toml:3` |
| `apps/web` |  | Échoué | Aucune instrumentation OpenTelemetry. (sur pièces) Preuve : `apps/web/package.json` |
| Application démarrable et pilotable en local `obs-run-locally` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | L’API démarre en local, mais il faut créer la base à la main avant. (sur pièces) Preuve : `pnpm --filter api dev` : échec sans base |
| `apps/web` |  | Réussi | `pnpm --filter web dev` démarre l’application et AGENTS.md donne la commande. (sur pièces) Preuve : `AGENTS.md:5` |
| Métriques DORA suivies `obs-dora-metrics` | 5 | Non vérifié | Aucun accès à la plateforme de déploiement. |
| Les agents lisent la télémétrie de production `obs-agents-read-prod` | 5 | Non vérifié | Question à poser à l’équipe. |
| Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucun outil ne regroupe les erreurs. (sur pièces) Preuve : `apps/api/pyproject.toml:3` |
| `apps/web` |  | Échoué | Aucun outil ne regroupe les erreurs. (sur pièces) Preuve : `apps/web/package.json` |
| Contrôle de santé et alertes `obs-health-alerts` | 4 | Partiel (0 sur 2 applications) |  |
| `apps/api` |  | Partiel | `/healthz` existe et le conteneur le sonde. Aucune alerte n’est versionnée. (sur pièces) Preuve : `apps/api/Dockerfile:2`, `apps/api/app/main.py:4` |
| `apps/web` |  | Échoué | Ni point de santé ni alerte. (sur pièces) Preuve : `apps/web/src/` |

### Gouvernance et revue (62 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Politique d’usage de l’IA écrite `gov-ai-policy` | 3 | Non vérifié | Aucune politique d’usage de l’IA dans le dépôt. Elle peut exister ailleurs : question à poser à l’équipe. |
| CODEOWNERS `gov-codeowners` | 3 | Réussi | CODEOWNERS couvre tout le dépôt et donne l’API à une équipe nommée. (sur pièces) Preuve : `.github/CODEOWNERS` |
| PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 3 | Partiel | 11 des 30 dernières PR portent une ligne `Co-Authored-By` d’un agent. Aucune règle ne le demande. (sur pièces) Preuve : `gh pr list --state merged --limit 30 --json commits` |
| Agents de maintenance `gov-maintenance-agents` | 5 | Échoué | Aucun workflow planifié ne lance un agent. (sur pièces) Preuve : `.github/workflows/` ne contient que `ci.yml` |
| Préparation aux agents mesurée dans le temps `gov-readiness-tracked` | 5 | Réussi | L’historique de cette évaluation est versionné : 5 évaluations depuis septembre. (sur pièces) Preuve : `docs/readiness/history.jsonl` |
| Revue adaptée au risque `gov-risk-based-review` | 3 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |
| Les développeurs participent à l’exploitation et aux incidents `gov-engineers-in-ops` | 5 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |
| Les développeurs savent expliquer ce qu’ils fusionnent `gov-engineers-explain` | 3 | Non vérifié | Pratique d’équipe, non vérifiable dans les fichiers. |

### Tickets et découverte des tâches (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Modèles de tickets `tasks-issue-templates` | 5 | Réussi | Deux modèles, bug et évolution, demandent le contexte, le résultat attendu et les étapes de reproduction. (sur pièces) Preuve : `.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml` |
| Modèle de PR `tasks-pr-template` | 3 | Réussi | Le modèle de PR a les sections Ticket, Summary et Verification. (sur pièces) Preuve : `.github/pull_request_template.md` |
| Étiquettes de type, de priorité et de périmètre `tasks-labels` | 5 | Partiel | Les étiquettes de type existent (`bug`, `feature`). Aucune étiquette de priorité ni de zone. (sur pièces) Preuve : `gh label list` |
| Backlog tenu à jour `tasks-backlog-health` | 5 | Partiel | 64 tickets ouverts, dont 23 sans activité depuis plus de 90 jours. (sur pièces) Preuve : `gh issue list --state open --limit 200 --json updatedAt` |

### Produit et expérimentation (75 %)

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Usage du produit instrumenté `product-usage-events` | 5 | Réussi |  |
| `apps/api` |  | Sans objet | L’usage est mesuré côté web. |
| `apps/web` |  | Réussi | PostHog enregistre l’inscription, l’ajout au panier et le paiement. (sur pièces) Preuve : `apps/web/src/lib/analytics.ts` |
| Une nouvelle erreur ouvre un ticket `product-error-to-ticket` | 5 | Non vérifié | Aucun outil de suivi des erreurs : sans objet tant que `obs-error-tracking` échoue, à revoir ensuite. |
| Expérimentations mesurées `product-experiments` | 5 | Partiel |  |
| `apps/api` |  | Sans objet | Les expériences se font côté web. |
| `apps/web` |  | Partiel | PostHog est installé, mais aucun flag ni aucune expérience n’est déclaré dans le code. (sur pièces) Preuve : `apps/web/src/lib/analytics.ts` |

## Critères d’extension et d’équipe, hors calcul du niveau

| Critère | Niveau | Statut | Constat |
|---|---|---|---|
| Services locaux démarrés en une commande `x-env-local-services` | 2 | Échoué |  |
| `apps/api` |  | Échoué | PostgreSQL doit être installé à la main. (sur pièces) Preuve : pas de fichier compose |
| `apps/web` |  | Sans objet | Le web n’a pas de service d’appui. |
| Schéma, migrations et données initiales versionnés `x-env-db-schema` | 2 | Partiel |  |
| `apps/api` |  | Partiel | Les migrations SQL sont versionnées. Aucune commande ne charge des données de test. (sur pièces) Preuve : `apps/api/migrations/001_init.sql` |
| `apps/web` |  | Sans objet | Le web n’a pas de base de données. |
| Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 2 | Partiel | Turborepo lance les tâches, mais `turbo.json` est vide : ni cache ni exécution limitée au code touché. (sur pièces) Preuve : `turbo.json` |
| L’agent a accès à la CLI de la forge `x-loop-vcs-cli` | 2 | Réussi | `gh` est installé et authentifié sur le poste d’évaluation. (sur pièces) Preuve : `gh auth status` : connecté |
| Hooks de l’agent pour les contrôles rapides `x-loop-agent-hooks` | 3 | Échoué | Aucun hook d’agent. (sur pièces) Preuve : pas de `.claude/settings.json` |
| Tests isolés et parallélisables `x-tests-isolation` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Partiel | Les tests partagent une seule base SQLite. Ils échouent avec `pytest -n 4`. (sur pièces) Preuve : `uv run pytest -n 4` : 7 failed |
| `apps/web` |  | Réussi | Vitest isole chaque fichier et tourne en parallèle. (sur pièces) Preuve : `pnpm --filter web test` : 8 workers |
| Dette technique suivie `x-quality-tech-debt-tracking` | 3 | Échoué | 11 commentaires TODO sans référence de ticket. (sur pièces) Preuve : `grep -rn TODO apps packages \| wc -l` : 11 |
| Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 | Échoué (0 sur 2 applications) |  |
| `apps/api` |  | Échoué | Rien ne détecte les requêtes N+1. (sur pièces) Preuve : `apps/api/pyproject.toml` |
| `apps/web` |  | Échoué | Aucun budget de taille pour les bundles. (sur pièces) Preuve : `apps/web/package.json` |
| Secrets servis par un gestionnaire de secrets `x-sec-secrets-management` | 2 | Échoué | Les secrets sont copiés à la main dans un `.env` local. (sur pièces) Preuve : `README.md` |
| Workflows de CI durcis `x-sec-ci-hardening` | 3 | Partiel | Le workflow déclare `permissions: {}` et épingle ses actions. Aucun outil ne le vérifie. (sur pièces) Preuve : `.github/workflows/ci.yml:2` |
| Tests de sécurité dynamiques (DAST) `x-sec-dast` | 4 | Sans objet |  |
| `apps/api` |  | Sans objet | Aucun environnement de préproduction à analyser. |
| `apps/web` |  | Sans objet | Aucun environnement de préproduction à analyser. |
| Traitement des données personnelles documenté `x-sec-personal-data` | 3 | Non vérifié (0 sur 2 applications) | apps/api: Question à poser à l’équipe.; apps/web: Question à poser à l’équipe. |
| `apps/api` |  | Non vérifié | Question à poser à l’équipe. |
| `apps/web` |  | Non vérifié | Question à poser à l’équipe. |
| Revue automatique à chaque PR `x-ci-automated-pr-review` | 3 | Échoué | Aucune revue automatique sur les pull requests. (sur pièces) Preuve : `.github/workflows/` |
| Déploiement automatisé depuis la branche principale `x-ci-deploy-automated` | 3 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | Le déploiement se fait depuis un poste de développeur. (sur pièces) Preuve : `README.md` |
| `apps/web` |  | Réussi | Chaque fusion sur `main` déploie le web. (sur pièces) Preuve : `vercel.json` |
| Environnement éphémère par PR `x-ci-preview-envs` | 4 | Partiel (1 sur 2 applications) |  |
| `apps/api` |  | Échoué | Aucun environnement par PR. (sur pièces) Preuve : `.github/workflows/` |
| `apps/web` |  | Réussi | Vercel publie une prévisualisation pour chaque PR. (sur pièces) Preuve : `vercel.json` |
| Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | Réussi | AGENTS.md est la seule source. CLAUDE.md se réduit à un import. (sur pièces) Preuve : `CLAUDE.md:1` |
| Instructions par composant `x-ctx-nested-instructions` | 3 | Échoué | Un seul AGENTS.md à la racine pour deux applications aux commandes différentes. (sur pièces) Preuve : `AGENTS.md` |
| Serveurs MCP configurés dans le dépôt `x-ctx-mcp-config` | 3 | Échoué | Aucune configuration MCP de projet. (sur pièces) Preuve : pas de `.mcp.json` |
| Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | Échoué | Aucune vue d’ensemble de l’architecture. (sur pièces) Preuve : pas de `ARCHITECTURE.md` |
| Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 4 | Échoué | Rien ne vérifie les chemins et les commandes cités dans AGENTS.md. (sur pièces) Preuve : `.github/workflows/ci.yml` |
| Procédures d’exploitation (runbooks) `x-obs-runbooks` | 3 | Échoué | Aucun runbook. (sur pièces) Preuve : pas de `docs/runbooks/` |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 | Non vérifié (0 sur 2 applications) | apps/api: Aucun accès à la télémétrie.; apps/web: Aucun accès à la télémétrie. |
| `apps/api` |  | Non vérifié | Aucun accès à la télémétrie. |
| `apps/web` |  | Non vérifié | Aucun accès à la télémétrie. |
| Guide de contribution, licence et politique de sécurité `x-gov-community-files` | 2 | Partiel | CODEOWNERS existe. Il manque CONTRIBUTING.md, la licence et SECURITY.md. (sur pièces) Preuve : `.github/` |
| Usage et coût des agents mesurés `x-gov-agent-usage-measured` | 4 | Non vérifié | Question à poser à l’équipe. |
| Tickets assignables à un agent `x-tasks-agent-dispatch` | 3 | Échoué | Aucun workflow ne lance un agent depuis un ticket. (sur pièces) Preuve : `.github/workflows/` |

## Méthode

Un critère vaut 2 points s’il est réussi, 1 s’il est partiel et 0 s’il est échoué. Les critères sans objet ou non vérifiés sortent du calcul. Un niveau est atteint quand ses critères obtiennent au moins 80 % de leurs points et que tous les niveaux inférieurs sont atteints. L’échelle est celle de l’Atlas AI SDLC (sdlc.edebost.com, CC BY 4.0) : une proposition, pas une norme. Un agent de code a jugé chaque critère à partir des preuves citées ici. Vérifiez la preuve avant d’agir sur un statut. Grille Atlas v2 : les prérequis propres à une application valent pour chacune. Les autres valent pour tout le dépôt. Il faut vérifier un comportement au niveau 1, cibler un test et lancer les contrôles rapides au niveau 2, vérifier les intégrations et détecter les secrets au niveau 3, exploiter la durée des tests au niveau 4 et constater des PR de maintenance automatisées au niveau 5.

agent-readiness 0.12.0. Atlas AI SDLC, https://sdlc.edebost.com/fr/fondations/ (CC BY 4.0)
