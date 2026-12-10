# Préparation aux agents — acme

**Niveau 2 — Vérifiable en local** · 58 % des points · profil `atlas` · généré le 2026-12-10

commit `1ed64ee76b` · Accès : files, exec · Évalué par : Claude Code · claude-fable-5-2

> L’agent vérifie et corrige seul son travail, en local.

## Depuis l’évaluation précédente (2026-11-30)

- Niveau : 2 → 2 · Taux : 51 % → 58 %
- En progrès : `ci-on-push`, `ci-under-10min`, `ci-branch-protection`, `ci-small-prs`
- En recul : —
- Piliers qui ont bougé : Intégration et livraison continues 14 % → 71 %

### Évolution

| Date | Commit | Niveau | Taux | Règles |
|---|---|---|---|---|
| 2026-09-14 | `4f1c2ab000` | 0 | 30 % | 0.3.0 |
| 2026-10-12 | `9be07d3000` | 0 | 39 % | 0.3.0 |
| 2026-11-09 | `c27a91e000` | 0 | 42 % | 0.3.0 |
| 2026-11-30 | `71d4e58000` | 2 | 51 % | 0.3.0 |
| 2026-12-10 | `1ed64ee76b` | 2 | 58 % | 0.3.0 |

## Niveaux

| Niveau | Taux | Seuil | Atteint | Critères |
|---|---|---|---|---|
| 1 — Exécutable | 100 % | 80 % | oui | 8 |
| 2 — Vérifiable en local | 91 % | 80 % | oui | 12 |
| 3 — Encadré | 57 % | 80 % | non | 28 |
| 4 — Rapide et observable | 21 % | 80 % | non | 17 |
| 5 — Auto-entretenu | 0 % | 80 % | non ⚠️ | 4 |

⚠️ = provisoire : trop de critères de ce niveau ne sont pas vérifiés

## Piliers

| Pilier | Taux | ✅ | 🟡 | ❌ | ➖ | ❔ |
|---|---|---|---|---|---|---|
| Environnement reproductible | 90 % | 4 | 1 | 0 | 0 | 1 |
| Boucle de rétroaction locale | 100 % | 5 | 0 | 0 | 0 | 0 |
| Tests | 30 % | 1 | 1 | 3 | 1 | 0 |
| Qualité du code et architecture | 58 % | 2 | 3 | 1 | 0 | 0 |
| Sécurité au plus tôt | 47 % | 2 | 3 | 3 | 0 | 0 |
| Intégration et livraison continues | 71 % | 5 | 0 | 2 | 0 | 1 |
| Documentation et contexte | 64 % | 4 | 1 | 2 | 0 | 1 |
| Observabilité | 45 % | 1 | 2 | 2 | 0 | 2 |
| Gouvernance et revue | 12 % | 0 | 1 | 3 | 0 | 4 |
| Tickets et découverte des tâches | 75 % | 3 | 0 | 1 | 0 | 0 |
| Produit et expérimentation | 0 % | 0 | 0 | 2 | 0 | 1 |

## Applications

| Application | Type | Stack | Niveau | Taux |
|---|---|---|---|---|
| `apps/api` | app | FastAPI, Python, SQL | 2 — Vérifiable en local | 58 % |
| `apps/web` | app | Next.js, React, TypeScript, JavaScript | 2 — Vérifiable en local | 58 % |
| `packages/ui` | lib | TypeScript | — | — |

## Ce qu’il faut pour atteindre le niveau suivant

**Niveau 3 — Encadré** · Taux 57 % · Points manquants : 10.2

- Plus petit lot d’actions : Âge minimal des dépendances (`sec-min-release-age`); CODEOWNERS (`gov-codeowners`); Seuil de couverture en CI (`tests-coverage-threshold`); SAST à chaque PR (`sec-sast`); PR d’agents identifiables, même politique de revue (`gov-agent-prs-identified`); Droits de l’agent imposés par la configuration (`sec-agent-permissions`); Vocabulaire du métier dans le dépôt (`ctx-domain-vocabulary`)
- Reste à vérifier: `env-isolated-from-prod`, `gov-ai-policy`, `gov-risk-based-review`, `gov-engineers-in-ops`, `gov-engineers-explain`

## Plan d’action

| # | Action | Niveau | Pilier | Effort | Qui | Comment |
|---|---|---|---|---|---|---|
| 1 | 🟡 Formatage automatique `quality-formatter` | 2 | Qualité du code et architecture | S | agent seul | Add the standard formatter, format the code base in one commit, and enforce it in hooks and CI. |
| 2 | 🟡 Détection des secrets avant le commit `sec-secret-scanning` | 2 | Sécurité au plus tôt | S | agent seul | Add gitleaks to the pre-commit hooks and to CI. Enable push protection on the forge. |
| 3 | 🟡 CLI de la forge disponible pour l’agent `x-loop-vcs-cli` _(non compté)_ | 2 | Boucle de rétroaction locale | S | agent avec vos réponses | Install the forge CLI in the setup script or dev container and document how the agent authenticates. |
| 4 | 🟡 Schéma et migrations de base versionnés `x-env-db-schema` _(non compté)_ | 2 | Environnement reproductible | M | agent avec vos réponses | Adopt a migration tool, commit the current schema as the baseline, and add a seed command. |
| 5 | ❌ Âge minimal des dépendances `sec-min-release-age` ⛔ | 3 | Sécurité au plus tôt | S | agent seul | Set minimumReleaseAge in the package manager or update bot (a few days). |
| 6 | ❌ CODEOWNERS `gov-codeowners` ⛔ | 3 | Gouvernance et revue | S | agent avec vos réponses | Draft CODEOWNERS from the directory layout and git history, and have the user confirm the owners. |
| 7 | 🟡 Seuil de couverture en CI `tests-coverage-threshold` ⛔ | 3 | Tests | S | agent seul | Enable coverage in the test command and set the threshold just under the current value. |
| 8 | 🟡 SAST à chaque PR `sec-sast` ⛔ | 3 | Sécurité au plus tôt | S | agent seul | Add a Semgrep or CodeQL workflow triggered on pull requests. |
| 9 | 🟡 PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` ⛔ | 3 | Gouvernance et revue | S | agent avec vos réponses | Adopt a commit trailer or PR label for agent work and state it in the contributing guide. |
| 10 | ❌ Droits de l’agent imposés par la configuration `sec-agent-permissions` ⛔ | 3 | Sécurité au plus tôt | M | agent avec vos réponses | Commit the agent's permission settings: denied paths (secrets, env files), allowed commands, sandbox or network policy. |
| 11 | ❌ Vocabulaire du métier dans le dépôt `ctx-domain-vocabulary` ⛔ | 3 | Documentation et contexte | M | agent avec vos réponses | Draft a glossary from the names used in the code and have the user correct each definition. |
| 12 | 🟡 Remplaçants locaux des services externes `env-local-service-doubles` ⛔ | 3 | Environnement reproductible | M | agent avec vos réponses | Add emulators or recorded fixtures for each external service and make tests use them by default. |
| 13 | 🟡 Décisions d’architecture consignées (ADR) `ctx-adr` ⛔ | 3 | Documentation et contexte | M | agent avec vos réponses | Create docs/adr/ with a template. Write the first records from decisions the user states; never invent a rationale. |
| 14 | 🟡 Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` ⛔ | 3 | Observabilité | M | agent avec vos réponses | Add an error tracker SDK with release and trace context. |
| 15 | 🟡 Journaux sans secrets ni données personnelles `sec-log-scrubbing` ⛔ | 3 | Sécurité au plus tôt | M | agent avec vos réponses | Configure the logger's redaction list for tokens, passwords and personal fields, with a test. |
| 16 | 🟡 Journaux structurés lisibles en local `obs-structured-logs` ⛔ | 3 | Observabilité | M | agent avec vos réponses | Adopt a structured logger, replace print-style logging, and document how to read logs locally. |
| 17 | ❌ Tests d’intégration ou de bout en bout `tests-integration-e2e` ⛔ | 3 | Tests | L | agent avec vos réponses | List the critical paths with the user, then add one integration or end-to-end test per path and run them in CI. |
| 18 | ❌ Branches courtes, intégration quotidienne `ci-trunk-daily` ⛔ | 3 | Intégration et livraison continues | L | décision d’équipe | Agree on trunk-based development: short branches, feature flags for unfinished work. |
| 19 | ❌ Workflows de CI durcis `x-sec-ci-hardening` _(non compté)_ | 3 | Sécurité au plus tôt | S | agent seul | Add explicit least-privilege permissions to each workflow and run actionlint or zizmor in CI. |
| 20 | 🟡 Hooks d’agent pour les contrôles rapides `x-loop-agent-hooks` _(non compté)_ | 3 | Boucle de rétroaction locale | S | agent seul | Add a post-edit or stop hook to the agent configuration that runs the fast check target. |
| 21 | ❌ Vue d’ensemble de l’architecture `x-ctx-architecture-doc` _(non compté)_ | 3 | Documentation et contexte | M | agent avec vos réponses | Draft ARCHITECTURE.md from the repository layout and have the user correct it. |
| 22 | 🟡 Tests isolés et parallélisables `x-tests-isolation` _(non compté)_ | 3 | Tests | M | agent avec vos réponses | Give each test worker its own database or schema and port, then enable parallel and random-order runs. |
| 23 | ❌ Durée des tests suivie `tests-duration-tracked` | 4 | Tests | S | agent seul | Turn on the runner's slowest-tests report and publish it as a CI artifact. |
| 24 | 🟡 Code mort, doublons et dépendances inutilisées détectés `quality-dead-dup-unused` | 4 | Qualité du code et architecture | S | agent seul | Add knip, jscpd, vulture, deptry or the ecosystem's equivalents, and run them in CI. |
| 25 | 🟡 Limite de taille ou de complexité `quality-size-complexity` | 4 | Qualité du code et architecture | S | agent seul | Enable the linter's complexity and max-lines rules with a threshold just above today's worst case. |
| 26 | ❌ Tests instables suivis `tests-flaky-tracked` | 4 | Tests | M | agent avec vos réponses | Enable flaky detection in the test runner or CI, add a quarantine tag and open a ticket per quarantined test. |
| 27 | ❌ Règles d’architecture vérifiées `quality-arch-rules` | 4 | Qualité du code et architecture | M | agent avec vos réponses | Write the intended layering with the user, encode it in the ecosystem's boundary tool, and run it in CI. |
| 28 | ❌ SBOM et provenance `sec-sbom-provenance` | 4 | Sécurité au plus tôt | M | agent seul | Add Syft for the SBOM and the forge's attestation action to the release workflow. |
| 29 | ❌ Notes de version et publication automatisées `ci-release-automation` | 4 | Intégration et livraison continues | M | agent seul | Add release-please or Changesets and adopt a commit convention it can read. |
| 30 | ❌ Traces et métriques en développement `obs-traces-metrics-dev` | 4 | Observabilité | M | agent avec vos réponses | Add OpenTelemetry instrumentation and a local collector and viewer in the dev compose file. |
| 31 | ❌ Application démarrable et pilotable en local `obs-run-locally` | 4 | Observabilité | M | agent avec vos réponses | Add a dev command that starts the app and its services, and document how an agent drives it (browser tool, seeded account). |
| 32 | ❌ Backlog tenu à jour `tasks-backlog-health` | 4 | Tickets et découverte des tâches | M | décision d’équipe | Run a triage pass, close stale tickets and add a stale-ticket automation. |
| 33 | ❌ Usage du produit instrumenté `product-usage-events` | 4 | Produit et expérimentation | M | agent avec vos réponses | Add an analytics SDK and instrument the key actions listed by the user. |
| 34 | ❌ Expériences mesurées `product-experiments` | 4 | Produit et expérimentation | M | agent avec vos réponses | Add a feature-flag tool with percentage rollout and connect it to analytics. |
| 35 | ❌ Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` _(non compté)_ | 4 | Documentation et contexte | S | agent seul | Add a CI step that checks every path and task named in AGENTS.md. |
| 36 | 🟡 Régressions de performance détectées par un outil `x-quality-perf-guards` _(non compté)_ | 4 | Qualité du code et architecture | M | agent avec vos réponses | Add the guard that fits the app: N+1 detector for ORMs, size budget for front ends, benchmark check for libraries. |
| 37 | 🟡 Environnement de prévisualisation par PR `x-ci-preview-envs` _(non compté)_ | 4 | Intégration et livraison continues | M | agent avec vos réponses | Enable preview deployments on pull requests and post the URL as a PR comment. |
| 38 | ❌ Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | Documentation et contexte | S | agent seul | Add a link and path checker (lychee or equivalent) to CI and on a schedule. |
| 39 | ❌ Préparation mesurée dans le temps `gov-readiness-tracked` | 5 | Gouvernance et revue | S | agent seul | Commit the results file of this assessment and add a scheduled job that compares against it. |
| 40 | ❌ Agents de maintenance `gov-maintenance-agents` | 5 | Gouvernance et revue | M | agent avec vos réponses | Schedule an agent workflow that opens small PRs for documentation drift and clean-up. |

⛔ = bloque le niveau suivant

## Détail des critères

### Environnement reproductible — 90 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi | Versions des outils fixées `env-tool-versions` | 1 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi (2/2) | Dépendances verrouillées `env-deps-locked` | 1 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Installation en une commande `env-one-command-setup` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Dev container ou image `env-devcontainer` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (1/2) | Remplaçants locaux des services externes `env-local-service-doubles` | 3 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |

### Boucle de rétroaction locale — 100 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi | Point d’entrée unique pour les tâches `loop-task-runner` | 1 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Mêmes commandes en local et en CI `loop-ci-local-parity` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi (2/2) | Un seul test en quelques secondes `loop-single-test` | 2 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Hooks avant le commit `loop-pre-commit-hooks` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Vérification locale complète en moins de 10 minutes `loop-full-check-under-10min` | 4 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |

### Tests — 30 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi (2/2) | Tests unitaires en local `tests-unit` | 1 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué (0/2) | Tests d’intégration ou de bout en bout `tests-integration-e2e` | 3 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ➖ Sans objet | Tests de contrat `tests-contract` | 3 |  |  |
| ↳ ➖ Sans objet | `apps/api` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ➖ Sans objet | `apps/web` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Tests instables suivis `tests-flaky-tracked` | 4 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| 🟡 Partiel (1/2) | Seuil de couverture en CI `tests-coverage-threshold` | 3 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Durée des tests suivie `tests-duration-tracked` | 4 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |

### Qualité du code et architecture — 58 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi (2/2) | Linter bloquant en CI `quality-linter` | 1 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (0/2) | Formatage automatique `quality-formatter` | 2 |  |  |
| ↳ 🟡 Partiel | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ 🟡 Partiel | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi (2/2) | Typage statique strict `quality-strict-types` | 2 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué (0/2) | Règles d’architecture vérifiées `quality-arch-rules` | 4 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| 🟡 Partiel (1/2) | Code mort, doublons et dépendances inutilisées détectés `quality-dead-dup-unused` | 4 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| 🟡 Partiel (1/2) | Limite de taille ou de complexité `quality-size-complexity` | 4 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |

### Sécurité au plus tôt — 47 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| 🟡 Partiel | Détection des secrets avant le commit `sec-secret-scanning` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel | SAST à chaque PR `sec-sast` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Dépendances analysées, épinglées et mises à jour `sec-deps-scanned-pinned-updated` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Droits de l’agent imposés par la configuration `sec-agent-permissions` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❌ Échoué | SBOM et provenance `sec-sbom-provenance` | 4 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ✅ Réussi | .gitignore complet `sec-gitignore` | 1 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Âge minimal des dépendances `sec-min-release-age` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| 🟡 Partiel (1/2) | Journaux sans secrets ni données personnelles `sec-log-scrubbing` | 3 |  |  |
| ↳ 🟡 Partiel | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |

### Intégration et livraison continues — 71 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi | Build et tests à chaque envoi `ci-on-push` | 1 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Verdict de la CI en moins de 10 minutes `ci-under-10min` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Branche principale protégée `ci-branch-protection` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Petites PR `ci-small-prs` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Retour arrière simple et courant `ci-rollback` | 4 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Branches courtes, intégration quotidienne `ci-trunk-daily` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ✅ Réussi (2/2) | Livraison par étapes avec retour arrière automatique `ci-progressive-delivery` | 4 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Notes de version et publication automatisées `ci-release-automation` | 4 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |

### Documentation et contexte — 64 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi | README avec les commandes `ctx-readme-commands` | 1 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Fichier d’instructions court `ctx-agent-instructions` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 2 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel | Décisions d’architecture consignées (ADR) `ctx-adr` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Documentation périmée détectée automatiquement `ctx-doc-freshness-check` | 5 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❌ Échoué | Vocabulaire du métier dans le dépôt `ctx-domain-vocabulary` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ✅ Réussi | Skills de l’équipe versionnées avec un responsable `ctx-team-skills` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi (2/2) | Documentation de l’API générée à partir du code `ctx-api-docs-generated` | 3 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |

### Observabilité — 45 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| 🟡 Partiel (1/2) | Journaux structurés lisibles en local `obs-structured-logs` | 3 |  |  |
| ↳ 🟡 Partiel | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué (0/2) | Traces et métriques en développement `obs-traces-metrics-dev` | 4 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❌ Échoué (0/2) | Application démarrable et pilotable en local `obs-run-locally` | 4 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❔ Non vérifié | Métriques DORA suivies `obs-dora-metrics` | 4 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Les agents lisent la télémétrie de production `obs-agents-read-prod` | 5 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (1/2) | Erreurs regroupées et suivies avec leur contexte `obs-error-tracking` | 3 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi (2/2) | Point de santé et alertes `obs-health-alerts` | 3 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |

### Gouvernance et revue — 12 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ❔ Non vérifié | Politique d’usage de l’IA écrite `gov-ai-policy` | 3 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | CODEOWNERS `gov-codeowners` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| 🟡 Partiel | PR d’agents identifiables, même politique de revue `gov-agent-prs-identified` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Agents de maintenance `gov-maintenance-agents` | 5 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❌ Échoué | Préparation mesurée dans le temps `gov-readiness-tracked` | 5 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❔ Non vérifié | Politique de revue selon le risque `gov-risk-based-review` | 3 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Les ingénieurs prennent part au diagnostic et à l’exploitation `gov-engineers-in-ops` | 3 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Les ingénieurs savent expliquer ce qu’ils fusionnent `gov-engineers-explain` | 3 |  | Configured in `mise.toml` and enforced by the CI job `test`. |

### Tickets et découverte des tâches — 75 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi | Modèles de tickets `tasks-issue-templates` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Modèle de PR `tasks-pr-template` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Étiquettes de type, de priorité et de zone `tasks-labels` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Backlog tenu à jour `tasks-backlog-health` | 4 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |

### Produit et expérimentation — 0 %

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ❌ Échoué (0/2) | Usage du produit instrumenté `product-usage-events` | 4 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❔ Non vérifié | Une erreur nouvelle ouvre un ticket `product-error-to-ticket` | 4 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué (0/2) | Expériences mesurées `product-experiments` | 4 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |

## Critères d’extension et personnalisés (hors calcul du niveau)

| Statut | Critère | Niveau | Preuve | Justification |
|---|---|---|---|---|
| ✅ Réussi (2/2) | Services locaux démarrés en une commande `x-env-local-services` | 2 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (1/2) | Schéma et migrations de base versionnés `x-env-db-schema` | 2 |  |  |
| ↳ 🟡 Partiel | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Orchestration du monorepo et cache de build `x-loop-monorepo-orchestration` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel | CLI de la forge disponible pour l’agent `x-loop-vcs-cli` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel | Hooks d’agent pour les contrôles rapides `x-loop-agent-hooks` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (1/2) | Tests isolés et parallélisables `x-tests-isolation` | 3 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Dette technique suivie `x-quality-tech-debt-tracking` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (1/2) | Régressions de performance détectées par un outil `x-quality-perf-guards` | 4 |  |  |
| ↳ ❌ Échoué | `apps/api` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Secrets fournis par un gestionnaire `x-sec-secrets-management` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Workflows de CI durcis `x-sec-ci-hardening` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ➖ Sans objet | Tests de sécurité dynamiques `x-sec-dast` | 4 |  |  |
| ↳ ➖ Sans objet | `apps/api` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ➖ Sans objet | `apps/web` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié (0/2) | Traitement des données personnelles documenté `x-sec-personal-data` | 3 |  |  |
| ↳ ❔ Non vérifié | `apps/api` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ❔ Non vérifié | `apps/web` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Revue automatique à chaque PR `x-ci-automated-pr-review` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi (2/2) | Déploiement automatisé depuis le tronc `x-ci-deploy-automated` | 3 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ✅ Réussi | `apps/web` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| 🟡 Partiel (1/2) | Environnement de prévisualisation par PR `x-ci-preview-envs` | 4 |  |  |
| ↳ ✅ Réussi | `apps/api` |  | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ❌ Échoué | `apps/web` |  | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ✅ Réussi | Une seule source d’instructions pour tous les agents `x-ctx-multi-agent-instructions` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Instructions par composant `x-ctx-nested-instructions` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Serveurs d’outils configurés dans le dépôt `x-ctx-mcp-config` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❌ Échoué | Vue d’ensemble de l’architecture `x-ctx-architecture-doc` | 3 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ❌ Échoué | Fichier d’instructions validé automatiquement `x-ctx-instructions-validated` | 4 | `.github/workflows/ci.yml:8` | No `.pre-commit-config.yaml`, no lefthook config and no versioned hook. |
| ✅ Réussi | Runbooks `x-obs-runbooks` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié (0/2) | Déploiements visibles dans la télémétrie `x-obs-deploy-markers` | 4 |  |  |
| ↳ ❔ Non vérifié | `apps/api` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ↳ ❔ Non vérifié | `apps/web` |  |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Guide de contribution, licence et politique de sécurité `x-gov-community-files` | 2 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |
| ❔ Non vérifié | Usage et coût des agents mesurés `x-gov-agent-usage-measured` | 4 |  | Configured in `mise.toml` and enforced by the CI job `test`. |
| ✅ Réussi | Tickets confiables à un agent `x-tasks-agent-dispatch` | 3 | `.github/workflows/ci.yml:8` | Configured in `mise.toml` and enforced by the CI job `test`. |

## Non vérifié

| Critère | Niveau | Accès requis | Justification |
|---|---|---|---|
| Environnement de l’agent isolé de la production `env-isolated-from-prod` | 3 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Retour arrière simple et courant `ci-rollback` | 4 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Tickets avec critères d’acceptation `ctx-ticket-acceptance` | 2 | external | Configured in `mise.toml` and enforced by the CI job `test`. |
| Métriques DORA suivies `obs-dora-metrics` | 4 | external | Configured in `mise.toml` and enforced by the CI job `test`. |
| Les agents lisent la télémétrie de production `obs-agents-read-prod` | 5 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Politique d’usage de l’IA écrite `gov-ai-policy` | 3 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Politique de revue selon le risque `gov-risk-based-review` | 3 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Les ingénieurs prennent part au diagnostic et à l’exploitation `gov-engineers-in-ops` | 3 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Les ingénieurs savent expliquer ce qu’ils fusionnent `gov-engineers-explain` | 3 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |
| Une erreur nouvelle ouvre un ticket `product-error-to-ticket` | 4 | external | Configured in `mise.toml` and enforced by the CI job `test`. |
| Traitement des données personnelles documenté `x-sec-personal-data` _(non compté)_ | 3 | interview |  |
| Déploiements visibles dans la télémétrie `x-obs-deploy-markers` _(non compté)_ | 4 | external |  |
| Usage et coût des agents mesurés `x-gov-agent-usage-measured` _(non compté)_ | 4 | interview | Configured in `mise.toml` and enforced by the CI job `test`. |

## Méthode

Chaque critère vaut réussi (2), partiel (1) ou échoué (0). Les critères sans objet et non vérifiés sortent du calcul. Un niveau est atteint quand ses critères obtiennent au moins 80 % des points et que tous les niveaux inférieurs sont atteints. Le modèle est l’échelle de l’Atlas AI SDLC (sdlc.edebost.com, CC BY 4.0). C’est une proposition, pas une norme. Les statuts ont été jugés par un agent de code à partir des preuves relevées : vérifiez la preuve avant d’agir sur un statut.

agent-readiness 0.3.0 · Atlas AI SDLC, https://sdlc.edebost.com/fr/fondations/ (CC BY 4.0)
