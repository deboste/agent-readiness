# acme: agent readiness

**Level 2 of 5, Locally verifiable.** The agent isolates a test and checks its fix before sharing code.

55% of the points across 59 counted criteria. Level 3 (Guarded) needs 80% of its points and has 50%: 9 points are missing. That is at least 5 criteria to improve. Required: Checks on merged changes. Level 2 is reached by less than one point: one more partial criterion would lose it.

Assessed on 13 December 2026 at commit 7c3e9a14b2, profile atlas, access repository files, forge and command runs, by Claude Code (claude-opus-5-5). Atlas v2.

Both the behavior check and the focused test ran locally.

Review the security findings before delegating.

## Next actions

One possible plan for level 3: 5 actions. Only prerequisites are mandatory. Other changes can replace the options if they earn enough points at this level. This plan assumes the selected criteria pass in full. Reassess after each change.

| Action | What to do | Effort | Who |
|---|---|---|---|
| Required: Checks on merged changes `ci-on-push` | For the last 20 changes already merged, verify that required checks passed before each merge, in CI or locally. The configuration alone does not justify changing CI. | under 1 h | check evidence first |
| One way to reach the threshold: Agent permissions enforced by configuration `sec-agent-permissions` | Commit a `.claude/settings.json` that denies reading `.env*` and writing to `packages/ui/generated`, and allows `pnpm` and `uv`. | 0.5 to 2 days | agent with your input |
| One way to reach the threshold: Architecture decision records `ctx-adr` | Create docs/adr/ with a template. Write the first records from decisions the team states; never invent a rationale. | guide: 0.5 to 2 days | agent with your input |
| One way to reach the threshold: Domain vocabulary in the repository `ctx-domain-vocabulary` | Draft a glossary from the names used in the code and have the team correct each definition. | guide: 0.5 to 2 days | agent with your input |
| One way to reach the threshold: Contract tests `tests-contract` | Add consumer or schema contract tests for each inter-service interface. | guide: over 2 days | agent with your input |

Level 3 criteria not verified yet: Agent environment isolated from production (`env-isolated-from-prod`, interview), Tickets carry acceptance criteria (`ctx-ticket-acceptance`, external tools), Written AI usage policy (`gov-ai-policy`, interview), Risk-based review policy (`gov-risk-based-review`, interview), Engineers can explain what they merge (`gov-engineers-explain`, interview). Each one can move the result: if it fails, these actions may no longer be enough.

## Project priorities

To decide what to delegate safely, review these risks and obstacles first, regardless of level.

- **Reduce risk**: Agent permissions enforced by configuration `sec-agent-permissions`. Commit a `.claude/settings.json` that denies reading `.env*` and writing to `packages/ui/generated`, and allows `pnpm` and `uv`.
- **Reduce risk**: SAST on every PR `sec-sast`. Add a CodeQL workflow for JavaScript and Python, triggered on `pull_request`.
- **Help agents work independently**: Checks on merged changes `ci-on-push`. For the last 20 changes already merged, verify that required checks passed before each merge, in CI or locally. The configuration alone does not justify changing CI.

Ask your agent to explain a finding, check the evidence, propose a change on a branch or draft tickets. Choose the scope before any edits or publication.

## Since the assessment of 30 November 2026

The level stays at 2. The share of points goes from 52% to 55%.

- Improved: Minimum release age for dependencies (`sec-min-release-age`), Issue templates (`tasks-issue-templates`)
- Regressed: Small PRs (`ci-small-prs`)
- Pillars that moved: Shift-left security, from 34% to 47%; Continuous integration and delivery, from 64% to 57%; Tickets and task discovery, from 50% to 75%

### Assessment history

| Date | Commit | Level | Points | Rules |
|---|---|---|---|---|
| 2026-09-14 | `4f1c2ab000` | 0 | 33% | 0.12.0 |
| 2026-10-12 | `9be07d3000` | 1 | 39% | 0.12.0 |
| 2026-11-09 | `c27a91e000` | 1 | 47% | 0.12.0 |
| 2026-11-30 | `71d4e58000` | 2 | 52% | 0.12.0 |
| 2026-12-13 | `7c3e9a14b2` | 2 | 55% | 0.12.0 |

## Levels

| Level | Name | Points | Threshold | Reached | Criteria |
|---|---|---|---|---|---|
| 1 | Runnable (8 from files, 2 run locally) | 100% | 80% | yes | 5 |
| 2 | Locally verifiable (12 from files, 2 run locally) | 80% | 80% | yes | 10 |
| 3 | Guarded (18 from files, 5 unconfirmed) | 50% | 80% | no, provisional | 20 |
| 4 | Fast and observable (28 from files, 1 unconfirmed) | 38% | 80% | no | 20 |
| 5 | Self-maintaining (11 from files, 4 unconfirmed) | 45% | 80% | no, provisional | 14 |

## Pillars

| Pillar | Points | Pass | Partial | Fail | Not verified |
|---|---|---|---|---|---|
| Reproducible environment | 60% | 2 | 2 | 1 | 1 |
| Local feedback loop | 100% | 5 | 0 | 0 | 0 |
| Tests | 29% | 1 | 1 | 4 | 0 |
| Code quality and architecture | 50% | 1 | 3 | 2 | 0 |
| Shift-left security | 47% | 3 | 2 | 3 | 0 |
| Continuous integration and delivery | 57% | 3 | 2 | 2 | 1 |
| Documentation and context | 43% | 3 | 0 | 4 | 1 |
| Observability | 35% | 0 | 3 | 2 | 2 |
| Governance and review | 62% | 2 | 1 | 1 | 4 |
| Tickets and task discovery | 75% | 2 | 2 | 0 | 0 |
| Product and experimentation | 75% | 1 | 1 | 0 | 1 |

## Applications

| Application | Kind | Stack | Level | Points |
|---|---|---|---|---|
| `apps/api` | app | FastAPI, Python, SQL | 1, Runnable | 54% |
| `apps/web` | app | Next.js, React, TypeScript, JavaScript | 2, Locally verifiable | 54% |
| `packages/ui` | lib | TypeScript | not scored |  |

## Other actions

Every other failed or partial criterion, grouped by level.

### Level 2 (4 actions)

| Action | What to do | Effort | Who |
|---|---|---|---|
| Local quality checks `quality-linter` | Expose the relevant checks locally and return a failure on violations. | guide: under 1 h | agent after approval |
| Recreate the environment `env-devcontainer` | Document missing system prerequisites and a clean setup. | guide: 0.5 to 2 days | agent after approval |
| One-command setup `env-one-command-setup` | Add a `setup` script that runs `pnpm install` then `uv sync`, and a `.env.example` at the root. | guide: 0.5 to 2 days | agent with your input |
| Strict static typing `quality-strict-types` | Enable strict mode, baseline existing errors per file, and block new ones in the gate. | guide: 0.5 to 2 days | agent with your input |

### Level 3 (6 actions)

| Action | What to do | Effort | Who |
|---|---|---|---|
| Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | Add `pnpm audit --prod` and `uv run pip-audit` to the CI workflow. | guide: under 1 h | agent after approval |
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | State in CONTRIBUTING.md that all agent work keeps its `Co-Authored-By` line, and add the `agent` label. | guide: under 1 h | agent with your input |
| Logs scrubbed of secrets and personal data `sec-log-scrubbing` | Configure the logger's redaction list for tokens, passwords and personal fields, with a test. | guide: 0.5 to 2 days | agent with your input |
| Local stand-ins for external services `env-local-service-doubles` | Add emulators or recorded fixtures for each external service and make tests use them by default. | guide: 0.5 to 2 days | agent with your input |
| Small PRs `ci-small-prs` | Write a 400-line limit per PR in AGENTS.md and CONTRIBUTING.md, and add a size label. | estimate with the team | team or administrator |
| Integration or end-to-end tests `tests-integration-e2e` | List the critical paths with the team, then add one integration or end-to-end test per path and run them in the gate. | guide: over 2 days | agent with your input |

### Level 4 (14 actions)

| Action | What to do | Effort | Who |
|---|---|---|---|
| Test duration tracked `tests-duration-tracked` | Turn on the runner's slowest-tests report and publish it as a CI artifact. | guide: under 1 h | agent after approval |
| Coverage threshold enforced by the gate `tests-coverage-threshold` | Enable coverage in the test command and set the threshold just under the current value. | guide: under 1 h | agent after approval |
| File size or complexity limit `quality-size-complexity` | Enable the linter's complexity and max-lines rules with a threshold just above today's worst case. | guide: under 1 h | agent after approval |
| SAST on every PR `sec-sast` | Add a CodeQL workflow for JavaScript and Python, triggered on `pull_request`. | guide: under 1 h | agent after approval |
| Dead code, duplicates and unused dependencies detected `quality-dead-dup-unused` | Add knip, jscpd, vulture, deptry or the ecosystem's equivalents, and run them in the gate. | guide: under 1 h | agent after approval |
| Flaky tests tracked `tests-flaky-tracked` | Enable flaky detection in the test runner or CI, add a quarantine tag and open a ticket per quarantined test. | guide: 0.5 to 2 days | agent with your input |
| Architecture rules enforced `quality-arch-rules` | Write the intended layering with the team, encode it in the ecosystem's boundary tool, and run it in the gate. | guide: 0.5 to 2 days | agent with your input |
| SBOM and provenance `sec-sbom-provenance` | Add Syft for the SBOM and the forge's attestation action to the release workflow. | guide: 0.5 to 2 days | agent after approval |
| Automated release notes and publishing `ci-release-automation` | Add release-please or Changesets and adopt a commit convention it can read. | guide: 0.5 to 2 days | agent after approval |
| Traces and metrics in development `obs-traces-metrics-dev` | Add OpenTelemetry instrumentation and a local collector and viewer in the dev compose file. | guide: 0.5 to 2 days | agent with your input |
| Errors grouped and tracked with context `obs-error-tracking` | Add an error tracker SDK with release and trace context. | guide: 0.5 to 2 days | agent with your input |
| Health endpoint and alerts `obs-health-alerts` | Add a health endpoint and versioned alert rules routed to the owning team. | guide: 0.5 to 2 days | agent with your input |
| Structured logs readable locally `obs-structured-logs` | Adopt a structured logger, replace print-style logging, and document how to read logs locally. | guide: 0.5 to 2 days | agent with your input |
| App runnable and drivable locally `obs-run-locally` | Add a dev command that starts the app and its services, and document how an agent drives it (browser tool, seeded account). | guide: 0.5 to 2 days | agent with your input |

### Level 5 (7 actions)

| Action | What to do | Effort | Who |
|---|---|---|---|
| Maintenance agents `gov-maintenance-agents` | Schedule an agent workflow that opens small PRs for documentation drift and clean-up. | guide: 0.5 to 2 days | agent with your input |
| Stale documentation detected automatically `ctx-doc-freshness-check` | Add a link and path checker (lychee or equivalent) to CI and on a schedule. | guide: under 1 h | agent after approval |
| Team skills versioned with an owner `ctx-team-skills` | Move shared skills into the repository and add a CODEOWNERS entry for each. | guide: under 1 h | agent with your input |
| Type, priority and area labels `tasks-labels` | Define the three label families and add a labeler or triage rule. | guide: under 1 h | agent with your input |
| Backlog kept healthy `tasks-backlog-health` | Run a triage pass, close stale tickets and add a stale-ticket automation. | estimate with the team | team or administrator |
| Controlled experiments `product-experiments` | Add a feature-flag tool with percentage rollout and connect it to analytics. | guide: 0.5 to 2 days | agent with your input |
| Staged rollout with automatic rollback `ci-progressive-delivery` | Introduce feature flags and a canary or staged deployment with health-based rollback. | estimate with the team | team or administrator |

### Outside the level calculation (19 actions)

| Action | What to do | Effort | Who |
|---|---|---|---|
| Contributing guide, license and security policy `x-gov-community-files` | Add the missing files. Ask the team for the license and the security contact. | guide: under 1 h | agent with your input |
| Local services start with one command `x-env-local-services` | Add a compose file for the backing services and a task that starts them. | guide: 0.5 to 2 days | agent after approval |
| Secrets come from a manager `x-sec-secrets-management` | Move secrets to a manager, rotate any that were committed, and document how to fetch them. | estimate with the team | team or administrator |
| Database schema and migrations versioned `x-env-db-schema` | Adopt a migration tool, commit the current schema as the baseline, and add a seed command. | guide: 0.5 to 2 days | agent with your input |
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | Add a workspace task runner with affected-only execution and caching, locally and in CI. | guide: 0.5 to 2 days | agent with your input |
| Agent hooks run fast checks `x-loop-agent-hooks` | Add a post-edit or stop hook to the agent configuration that runs the fast check target. | guide: under 1 h | agent after approval |
| Technical debt tracked `x-quality-tech-debt-tracking` | Add a lint rule requiring a ticket reference on TODO and FIXME comments. | guide: under 1 h | agent after approval |
| Automated review on every PR `x-ci-automated-pr-review` | Add a review agent workflow on pull requests, with the team's review checklist. | guide: under 1 h | agent with your input |
| Component-level instructions `x-ctx-nested-instructions` | Add a short AGENTS.md per app with its own commands and pitfalls, and link them from the root file. | guide: under 1 h | agent with your input |
| MCP servers configured in the repository `x-ctx-mcp-config` | Commit a project MCP configuration for the servers the team uses, with environment variable references for credentials. | guide: under 1 h | agent with your input |
| CI workflows hardened `x-sec-ci-hardening` | Add explicit least-privilege permissions to each workflow and run actionlint or zizmor in CI. | guide: under 1 h | agent after approval |
| Architecture overview `x-ctx-architecture-doc` | Draft ARCHITECTURE.md from the repository layout and have the team correct it. | guide: 0.5 to 2 days | agent with your input |
| Runbooks `x-obs-runbooks` | Write a runbook per recurring incident or operation from what the team describes. | guide: 0.5 to 2 days | agent with your input |
| Tickets can be handed to an agent `x-tasks-agent-dispatch` | Add a workflow that starts the agent on a labelled or assigned ticket. | guide: 0.5 to 2 days | agent with your input |
| Deployment automated from trunk `x-ci-deploy-automated` | Add a deployment workflow triggered from the default branch, with environment protection. | guide: 0.5 to 2 days | agent with your input |
| Tests isolated and parallelisable `x-tests-isolation` | Give each test worker its own database or schema and port, then enable parallel and random-order runs. | guide: 0.5 to 2 days | agent with your input |
| Instruction file validated automatically `x-ctx-instructions-validated` | Add a check that verifies every path and task named in AGENTS.md. | guide: under 1 h | agent after approval |
| Performance regressions caught by tooling `x-quality-perf-guards` | Add the guard that fits the app: N+1 detector for ORMs, size budget for front ends, benchmark check for libraries. | guide: 0.5 to 2 days | agent with your input |
| Preview environment per PR `x-ci-preview-envs` | Enable preview deployments on pull requests and post the URL as a PR comment. | guide: 0.5 to 2 days | agent with your input |

## Every criterion

### Reproducible environment (60%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Compatible tool versions `env-tool-versions` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | `mise.toml` pins Node 22 and Python 3.13. `package.json` pins pnpm 10.0.0. (from files) Evidence: `mise.toml:2`, `package.json:1` |
| `apps/web` |  | Pass | `mise.toml` pins Node 22 and Python 3.13. `package.json` pins pnpm 10.0.0. (from files) Evidence: `mise.toml:2`, `package.json:1` |
| Reproducible dependencies `env-deps-locked` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | `uv.lock` is committed and CI installs with `uv sync --frozen`. (from files) Evidence: `apps/api/uv.lock` |
| `apps/web` |  | Pass | `pnpm-lock.yaml` is committed and CI installs with `--frozen-lockfile`. (from files) Evidence: `.github/workflows/ci.yml:8` |
| One-command setup `env-one-command-setup` | 2 | Partial | `pnpm install` is enough for the web app. The API also needs `uv sync`, and no `.env.example` lists the variables. (from files) Evidence: `README.md:3` |
| Agent environment isolated from production `env-isolated-from-prod` | 3 | Not verified | No file says which credentials the agents use. Ask the team. |
| Recreate the environment `env-devcontainer` | 2 | Fail | No dev container or development image. (from files) Evidence: no `.devcontainer/` |
| Local stand-ins for external services `env-local-service-doubles` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Pass | Calls to Stripe and the mail service are replayed from cassettes. The network is off during tests. (from files) Evidence: `apps/api/tests/conftest.py:12` |
| `apps/web` |  | Fail | The Playwright tests call the staging API. (from files) Evidence: `apps/web/playwright.config.ts:8` |

### Local feedback loop (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Build or run the project `loop-task-runner` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | The `package.json` scripts and Turborepo expose `lint`, `test`, `build` and `check`. (from files) Evidence: `package.json:1`, `turbo.json` |
| `apps/web` |  | Pass | The `package.json` scripts and Turborepo expose `lint`, `test`, `build` and `check`. (from files) Evidence: `package.json:1`, `turbo.json` |
| Same commands locally and in CI `loop-ci-local-parity` | 2 | Pass | CI runs `pnpm test`, the same command as in the README and AGENTS.md. (from files) Evidence: `.github/workflows/ci.yml:9`, `AGENTS.md:3` |
| Focused behavior check `loop-single-test` | 2 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | The documented file-level command reports expected and actual HTTP status codes. (run locally) Evidence: `uv run pytest tests/test_main.py`: 1.4 s |
| `apps/web` |  | Pass | The documented page test identifies the missing text. (run locally) Evidence: `pnpm --filter web test src/page.test.tsx`: 2.1 s |
| Fast local checks `loop-pre-commit-hooks` | 2 | Pass | lefthook runs the linter and gitleaks before each commit. (from files) Evidence: `lefthook.yml:1` |
| Full local check under 10 minutes `loop-full-check-under-10min` | 4 | Pass | `pnpm check` passes in 4 min 12 s on a laptop with an empty Turborepo cache. (from files) Evidence: `time pnpm check`: 4 min 12 s |

### Tests (29%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local behavior check `tests-unit` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | The offline suite checks that the API rejects invalid requests. (run locally) Evidence: `uv run pytest`: 42 passed, 6.1 s |
| `apps/web` |  | Pass | Vitest checks the error message shown for invalid input. (run locally) Evidence: `pnpm --filter web test`: 118 passed, 9.3 s |
| Integration or end-to-end tests `tests-integration-e2e` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | Three integration tests cover order creation. Refunds and export have none. (from files) Evidence: `apps/api/tests/integration/` |
| `apps/web` |  | Pass | Playwright covers login, cart and checkout. It runs in CI. (from files) Evidence: `apps/web/e2e/`, `.github/workflows/ci.yml:9` |
| Contract tests `tests-contract` | 3 | Fail |  |
| `apps/api` |  | Fail | Nothing checks that the API matches the schema the web app uses. (from files) Evidence: no schema test in `apps/api/tests/` |
| `apps/web` |  | Not applicable | The web app publishes no interface that another service uses. |
| Flaky tests tracked `tests-flaky-tracked` | 4 | Fail | Vitest retries failed tests twice and records nothing. (from files) Evidence: `apps/web/vitest.config.ts:9` |
| Coverage threshold enforced by the gate `tests-coverage-threshold` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Coverage is not measured. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Fail | Vitest measures coverage, but no threshold fails CI. (from files) Evidence: `apps/web/vitest.config.ts:6` |
| Test duration tracked `tests-duration-tracked` | 4 | Fail | No report of the slowest tests. (from files) Evidence: `.github/workflows/ci.yml` |

### Code quality and architecture (50%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local quality checks `quality-linter` | 2 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The local check runs the formatter but skips Ruff lint rules. (from files) Evidence: `apps/api/pyproject.toml:5` |
| `apps/web` |  | Pass | ESLint runs in `pnpm lint`, which the hook and CI both run. (from files) Evidence: `apps/web/eslint.config.js`, `lefthook.yml:4` |
| Automatic formatting `quality-formatter` | 2 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | `ruff format --check` is part of the `lint` script. (from files) Evidence: `apps/api/pyproject.toml:5` |
| `apps/web` |  | Pass | `pnpm lint` checks Prettier formatting. (from files) Evidence: `apps/web/package.json` |
| Strict static typing `quality-strict-types` | 2 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The code has type annotations, but no type checker runs. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Pass | TypeScript is in strict mode and `tsc --noEmit` runs in `pnpm lint`. (from files) Evidence: `apps/web/tsconfig.json:1` |
| Architecture rules enforced `quality-arch-rules` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Nothing stops `app/routes` from importing `app/db` directly. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Fail | Nothing stops a component from importing server code. (from files) Evidence: `apps/web/eslint.config.js` |
| Dead code, duplicates and unused dependencies detected `quality-dead-dup-unused` | 4 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Partial | Ruff flags unused imports. Nothing detects dead code or unused dependencies. (from files) Evidence: `apps/api/pyproject.toml:5` |
| `apps/web` |  | Partial | ESLint flags unused variables. Nothing detects dead exports. (from files) Evidence: `apps/web/eslint.config.js` |
| File size or complexity limit `quality-size-complexity` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | No complexity limit. `app/orders.py` is 940 lines long. (from files) Evidence: `apps/api/app/orders.py` |
| `apps/web` |  | Fail | No size or complexity limit. (from files) Evidence: `apps/web/eslint.config.js` |

### Shift-left security (47%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | 3 | Pass | gitleaks runs in the hook and in CI. (from files) Evidence: `lefthook.yml:6`, `.github/workflows/ci.yml:10` |
| SAST on every PR `sec-sast` | 4 | Fail | No static security analysis runs on pull requests. (from files) Evidence: `.github/workflows/` contains only `ci.yml` |
| Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | 3 | Partial | Renovate proposes updates and actions are pinned by SHA. No vulnerability scan runs. (from files) Evidence: `renovate.json`, `.github/workflows/ci.yml:7` |
| Agent permissions enforced by configuration `sec-agent-permissions` | 3 | Fail | AGENTS.md states the agent's limits. No configuration enforces them. (from files) Evidence: no `.claude/settings.json` |
| SBOM and provenance `sec-sbom-provenance` | 4 | Fail | Images are published with no SBOM or attestation. (from files) Evidence: `.github/workflows/` |
| Local files kept out of Git `sec-gitignore` | 2 | Pass | `.gitignore` covers `node_modules`, `.env` and `dist`. No such file is tracked. (from files) Evidence: `.gitignore`, `git ls-files \| grep -c '\.env$'`: 0 |
| Minimum release age for dependencies `sec-min-release-age` | 4 | Pass | pnpm waits 3 days before installing a new version, and so does Renovate. (from files) Evidence: `pnpm-workspace.yaml:4`, `renovate.json:3` |
| Logs scrubbed of secrets and personal data `sec-log-scrubbing` | 3 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Partial | structlog masks `password` and `token`. Email addresses are logged in plain text. (from files) Evidence: `apps/api/app/logging.py:9` |
| `apps/web` |  | Fail | Errors go to the console with the full user object. (from files) Evidence: `apps/web/src/lib/log.ts:4` |

### Continuous integration and delivery (57%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Checks on merged changes `ci-on-push` | 3 | Partial | The workflow defines build and test jobs. We have not verified whether these jobs passed before each change was merged. (from files) Evidence: `.github/workflows/ci.yml:1` |
| CI verdict under 10 minutes `ci-under-10min` | 4 | Pass | CI returns a result in 6 min 40 s, median over the last 20 runs. (from files) Evidence: `gh run list --workflow ci.yml --limit 20` |
| Main branch protected `ci-branch-protection` | 3 | Pass | `main` rejects direct pushes and requires the `test` check and a review. (from files) Evidence: `gh api repos/acme/acme/rules/branches/main` |
| Small PRs `ci-small-prs` | 3 | Partial | The median is 180 lines, but 6 of the last 30 PRs exceed 800 lines. No written rule. (from files) Evidence: `gh pr list --state merged --limit 30 --json additions,deletions` |
| Rollback is simple and routine `ci-rollback` | 4 | Not verified | No operating procedure describes how to roll back. Ask the team. |
| Short-lived branches, daily integration `ci-trunk-daily` | 4 | Pass | The last 30 PRs were merged in under 2 days. No branch is older than 5 days. (from files) Evidence: `gh pr list --state merged --limit 30 --json createdAt,mergedAt` |
| Staged rollout with automatic rollback `ci-progressive-delivery` | 5 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Each deploy replaces all instances at once. (from files) Evidence: `apps/api/Dockerfile` |
| `apps/web` |  | Fail | No feature flags and no staged rollout. (from files) Evidence: `apps/web/package.json` |
| Automated release notes and publishing `ci-release-automation` | 4 | Fail | Versions and release notes are written by hand. (from files) Evidence: no `release-please` or `.changeset/` |

### Documentation and context (43%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Accessible setup and verification guide `ctx-readme-commands` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | The README covers install, build and test commands for both apps. (from files) Evidence: `README.md:3` |
| `apps/web` |  | Pass | The README covers install, build and test commands for both apps. (from files) Evidence: `README.md:3` |
| Short agent instruction file `ctx-agent-instructions` | 2 | Pass | AGENTS.md is 5 lines long: the test command, the generated folder not to edit, and the start command. CLAUDE.md imports it. (from files) Evidence: `AGENTS.md`, `CLAUDE.md:1` |
| Tickets carry acceptance criteria `ctx-ticket-acceptance` | 3 | Not verified | Tickets live in Linear. No access to Linear was granted. |
| Architecture decision records `ctx-adr` | 3 | Fail | No architecture decisions are recorded. (from files) Evidence: no `docs/adr/` |
| Stale documentation detected automatically `ctx-doc-freshness-check` | 5 | Fail | Nothing checks the links or paths cited in the docs. (from files) Evidence: `.github/workflows/` |
| Domain vocabulary in the repository `ctx-domain-vocabulary` | 3 | Fail | The code uses `order`, `basket` and `cart` for the same thing. No glossary settles it. (from files) Evidence: `apps/api/app/models.py`, `apps/web/src/cart/` |
| Team skills versioned with an owner `ctx-team-skills` | 5 | Fail | No skills are committed to the repo. (from files) Evidence: no `.claude/skills/` |
| API documentation generated from code `ctx-api-docs-generated` | 4 | Pass |  |
| `apps/api` |  | Pass | FastAPI generates the OpenAPI schema, and CI fails if the committed file differs from it. (from files) Evidence: `apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9` |
| `apps/web` |  | Not applicable | The web app exposes no API. |

### Observability (35%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Structured logs readable locally `obs-structured-logs` | 4 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Pass | structlog writes JSON, readable locally with `pnpm --filter api dev`. (from files) Evidence: `apps/api/app/main.py:1` |
| `apps/web` |  | Partial | The Next server writes free text with `console.log`. (from files) Evidence: `apps/web/src/lib/log.ts` |
| Traces and metrics in development `obs-traces-metrics-dev` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | No OpenTelemetry instrumentation. (from files) Evidence: `apps/api/pyproject.toml:3` |
| `apps/web` |  | Fail | No OpenTelemetry instrumentation. (from files) Evidence: `apps/web/package.json` |
| App runnable and drivable locally `obs-run-locally` | 4 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The API starts locally, but you have to create the database by hand first. (from files) Evidence: `pnpm --filter api dev`: fails without a database |
| `apps/web` |  | Pass | `pnpm --filter web dev` starts the app, and AGENTS.md gives the command. (from files) Evidence: `AGENTS.md:5` |
| DORA metrics tracked `obs-dora-metrics` | 5 | Not verified | No access to the deployment platform. |
| Agents read production telemetry `obs-agents-read-prod` | 5 | Not verified | Ask the team. |
| Errors grouped and tracked with context `obs-error-tracking` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | No tool groups errors. (from files) Evidence: `apps/api/pyproject.toml:3` |
| `apps/web` |  | Fail | No tool groups errors. (from files) Evidence: `apps/web/package.json` |
| Health endpoint and alerts `obs-health-alerts` | 4 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Partial | `/healthz` exists and the container probes it. No alerts are committed. (from files) Evidence: `apps/api/Dockerfile:2`, `apps/api/app/main.py:4` |
| `apps/web` |  | Fail | No health endpoint and no alerts. (from files) Evidence: `apps/web/src/` |

### Governance and review (62%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Written AI usage policy `gov-ai-policy` | 3 | Not verified | The repo has no AI usage policy. One may exist elsewhere, so ask the team. |
| CODEOWNERS `gov-codeowners` | 3 | Pass | CODEOWNERS covers the whole repo and assigns the API to a named team. (from files) Evidence: `.github/CODEOWNERS` |
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | 3 | Partial | 11 of the last 30 PRs carry an agent's `Co-Authored-By` line. No rule requires it. (from files) Evidence: `gh pr list --state merged --limit 30 --json commits` |
| Maintenance agents `gov-maintenance-agents` | 5 | Fail | No scheduled workflow runs an agent. (from files) Evidence: `.github/workflows/` contains only `ci.yml` |
| Readiness measured over time `gov-readiness-tracked` | 5 | Pass | The history of this assessment is committed: 5 assessments since September. (from files) Evidence: `docs/readiness/history.jsonl` |
| Risk-based review policy `gov-risk-based-review` | 3 | Not verified | Team practice. The files cannot show it. |
| Engineers take part in diagnosis and operations `gov-engineers-in-ops` | 5 | Not verified | Team practice. The files cannot show it. |
| Engineers can explain what they merge `gov-engineers-explain` | 3 | Not verified | Team practice. The files cannot show it. |

### Tickets and task discovery (75%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Issue templates `tasks-issue-templates` | 5 | Pass | Two templates, bug and feature, ask for context, the expected result and steps to reproduce. (from files) Evidence: `.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml` |
| PR template `tasks-pr-template` | 3 | Pass | The PR template has Ticket, Summary and Verification sections. (from files) Evidence: `.github/pull_request_template.md` |
| Type, priority and area labels `tasks-labels` | 5 | Partial | Type labels exist (`bug`, `feature`). There are no priority or area labels. (from files) Evidence: `gh label list` |
| Backlog kept healthy `tasks-backlog-health` | 5 | Partial | 64 open tickets, 23 of them with no activity for over 90 days. (from files) Evidence: `gh issue list --state open --limit 200 --json updatedAt` |

### Product and experimentation (75%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Product usage instrumented `product-usage-events` | 5 | Pass |  |
| `apps/api` |  | Not applicable | Usage is measured on the web side. |
| `apps/web` |  | Pass | PostHog records sign-up, add to cart and checkout. (from files) Evidence: `apps/web/src/lib/analytics.ts` |
| New errors open a ticket `product-error-to-ticket` | 5 | Not verified | No error tracking tool. This does not apply while `obs-error-tracking` fails. Check it again after that. |
| Controlled experiments `product-experiments` | 5 | Partial |  |
| `apps/api` |  | Not applicable | Experiments run on the web side. |
| `apps/web` |  | Partial | PostHog is installed, but the code declares no flags and no experiments. (from files) Evidence: `apps/web/src/lib/analytics.ts` |

## Extension and team criteria, outside the level calculation

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local services start with one command `x-env-local-services` | 2 | Fail |  |
| `apps/api` |  | Fail | PostgreSQL must be installed by hand. (from files) Evidence: no compose file |
| `apps/web` |  | Not applicable | The web app has no backing service. |
| Database schema and migrations versioned `x-env-db-schema` | 2 | Partial |  |
| `apps/api` |  | Partial | SQL migrations are committed. No command loads test data. (from files) Evidence: `apps/api/migrations/001_init.sql` |
| `apps/web` |  | Not applicable | The web app has no database. |
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | 2 | Partial | Turborepo runs the tasks, but `turbo.json` is empty: no caching, and no way to run only what the change touched. (from files) Evidence: `turbo.json` |
| Forge CLI available to the agent `x-loop-vcs-cli` | 2 | Pass | `gh` is installed and authenticated on the assessment machine. (from files) Evidence: `gh auth status`: logged in |
| Agent hooks run fast checks `x-loop-agent-hooks` | 3 | Fail | No agent hooks. (from files) Evidence: no `.claude/settings.json` |
| Tests isolated and parallelisable `x-tests-isolation` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The tests share a single SQLite database. They fail with `pytest -n 4`. (from files) Evidence: `uv run pytest -n 4`: 7 failed |
| `apps/web` |  | Pass | Vitest isolates each file and runs in parallel. (from files) Evidence: `pnpm --filter web test`: 8 workers |
| Technical debt tracked `x-quality-tech-debt-tracking` | 3 | Fail | 11 TODO comments with no ticket reference. (from files) Evidence: `grep -rn TODO apps packages \| wc -l`: 11 |
| Performance regressions caught by tooling `x-quality-perf-guards` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Nothing detects N+1 queries. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Fail | No bundle size budget. (from files) Evidence: `apps/web/package.json` |
| Secrets come from a manager `x-sec-secrets-management` | 2 | Fail | Secrets are copied by hand into a local `.env`. (from files) Evidence: `README.md` |
| CI workflows hardened `x-sec-ci-hardening` | 3 | Partial | The workflow declares `permissions: {}` and pins its actions. No tool checks this. (from files) Evidence: `.github/workflows/ci.yml:2` |
| Dynamic security testing `x-sec-dast` | 4 | Not applicable |  |
| `apps/api` |  | Not applicable | No staging environment to scan. |
| `apps/web` |  | Not applicable | No staging environment to scan. |
| Personal data handling documented `x-sec-personal-data` | 3 | Not verified (0 of 2 applications) | apps/api: Ask the team.; apps/web: Ask the team. |
| `apps/api` |  | Not verified | Ask the team. |
| `apps/web` |  | Not verified | Ask the team. |
| Automated review on every PR `x-ci-automated-pr-review` | 3 | Fail | No automated review on pull requests. (from files) Evidence: `.github/workflows/` |
| Deployment automated from trunk `x-ci-deploy-automated` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Fail | Deploys run from a developer's machine. (from files) Evidence: `README.md` |
| `apps/web` |  | Pass | Every merge to `main` deploys the web app. (from files) Evidence: `vercel.json` |
| Preview environment per PR `x-ci-preview-envs` | 4 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Fail | No per-PR environment. (from files) Evidence: `.github/workflows/` |
| `apps/web` |  | Pass | Vercel publishes a preview for each PR. (from files) Evidence: `vercel.json` |
| One instruction source for every agent `x-ctx-multi-agent-instructions` | 2 | Pass | AGENTS.md is the only source. CLAUDE.md is just an import. (from files) Evidence: `CLAUDE.md:1` |
| Component-level instructions `x-ctx-nested-instructions` | 3 | Fail | A single AGENTS.md at the root covers two apps with different commands. (from files) Evidence: `AGENTS.md` |
| MCP servers configured in the repository `x-ctx-mcp-config` | 3 | Fail | No project MCP configuration. (from files) Evidence: no `.mcp.json` |
| Architecture overview `x-ctx-architecture-doc` | 3 | Fail | No architecture overview. (from files) Evidence: no `ARCHITECTURE.md` |
| Instruction file validated automatically `x-ctx-instructions-validated` | 4 | Fail | Nothing checks the paths and commands cited in AGENTS.md. (from files) Evidence: `.github/workflows/ci.yml` |
| Runbooks `x-obs-runbooks` | 3 | Fail | No runbooks. (from files) Evidence: no `docs/runbooks/` |
| Deployments visible in telemetry `x-obs-deploy-markers` | 4 | Not verified (0 of 2 applications) | apps/api: No access to telemetry.; apps/web: No access to telemetry. |
| `apps/api` |  | Not verified | No access to telemetry. |
| `apps/web` |  | Not verified | No access to telemetry. |
| Contributing guide, license and security policy `x-gov-community-files` | 2 | Partial | CODEOWNERS exists. CONTRIBUTING.md, the license and SECURITY.md are missing. (from files) Evidence: `.github/` |
| Agent usage and cost measured `x-gov-agent-usage-measured` | 4 | Not verified | Ask the team. |
| Tickets can be handed to an agent `x-tasks-agent-dispatch` | 3 | Fail | No workflow starts an agent from a ticket. (from files) Evidence: `.github/workflows/` |

## Method

A criterion scores 2 when it passes, 1 when it is partial and 0 when it fails. Criteria that are not applicable or not verified leave the calculation. A level is reached when its criteria get at least 80% of their points and every lower level is reached. The scale comes from the Atlas AI SDLC (sdlc.edebost.com, CC BY 4.0), a proposal and not a standard. A coding agent judged each criterion from the evidence quoted here. Check the evidence before you act on a status. Atlas v2: app prerequisites apply to each app. Shared prerequisites apply once per repository. Level 1 requires a behavior check; level 2, a focused test and fast checks; level 3, verified integrations and secret scanning; level 4, action on test timings; level 5, recurring maintenance pull requests from agents.

agent-readiness 0.12.0. Atlas AI SDLC, https://sdlc.edebost.com/en/foundations/ (CC BY 4.0)
