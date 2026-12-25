# acme: agent readiness

**Level 2 of 5, Locally verifiable.** The agent isolates a test and checks its fix before sharing code.

Overall score: 46% of the available points across 79 criteria. Level 3 (Guarded): 41% earned, 80% required. You need 17.8 more points. That means improving your score on at least 12 criteria. Required: Enforced task boundaries, Checks on merged changes. You cleared the threshold for level 2 by less than a point. A single change could put you below it. Level 3: 19/46.

Assessed by Claude Code (claude-opus-5-5) on 14 December 2026 at commit 7c3e9a14b2. Profile: Atlas v5. Access: repository files, Git hosting service and command execution.

**Verification status**

- Setup: not confirmed
- Build or launch: based on files only, no run observed
- Behavior test: run locally
- Single test: run locally

Review the security findings before delegating.

## Next actions

Here’s one way to reach level 3 in 12 steps. You must meet all prerequisites. For the remaining points, you can choose other fixes at the same level. This estimate assumes every selected criterion passes. Reassess after each change.

| Action | What to do | Who |
|---|---|---|
| Required: Enforced task boundaries `sec-agent-permissions` | Propose a rule that protects `.env` files and prevents edits to `packages/ui/generated`. Check that the active profile denies writes to `packages/ui/generated`. | agent with your input |
| Required: Checks on merged changes `ci-on-push` | Read only. Of the last 20 changes, count those whose checks passed on the relevant revision before integration, not afterwards. At least 16 must qualify. Record missing results separately. Match the `ci.yml` build and test jobs for the web app and API to each change and check their completion times. | check evidence first |
| One way to reach the threshold: Contract tests `tests-contract` | Add consumer or schema contract tests for each inter-service interface. | agent with your input |
| One way to reach the threshold: Architecture decision records `ctx-adr` | Create docs/adr/ with a template. Write the first records from decisions the team states; never invent a rationale. | agent with your input |
| One way to reach the threshold: Component-level instructions `x-ctx-nested-instructions` | Add a short AGENTS.md per app with its own commands and pitfalls, and link them from the root file. | agent with your input |
| One way to reach the threshold: Architecture overview `x-ctx-architecture-doc` | Map `apps/web`, `apps/api` and `packages/ui` in `ARCHITECTURE.md`. Trace checkout from the web app to the API using the documented paths. | agent with your input |
| One way to reach the threshold: Dependency outages `remote-failure` | Simulate an outage locally and assert the time bound and fallback or error. | agent with your input |
| One way to reach the threshold: Logs scrubbed of secrets and personal data `sec-log-scrubbing` | Configure the logger's redaction list for tokens, passwords and personal fields, with a test. | agent with your input |
| One way to reach the threshold: Local stand-ins for external services `env-local-service-doubles` | Add emulators or recorded fixtures for each external service and make tests use them by default. | agent with your input |
| One way to reach the threshold: Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | Add `pnpm audit --prod` and `uv run pip-audit` to the CI workflow. | agent after approval |
| One way to reach the threshold: CI workflows hardened `x-sec-ci-hardening` | Add explicit least-privilege permissions to each workflow and run actionlint or zizmor in CI. | agent after approval |
| One way to reach the threshold: Small PRs `ci-small-prs` | Write a 400-line limit per PR in AGENTS.md and CONTRIBUTING.md, and add a size label. | team or administrator |

Remaining checks for level 3: Agent environment isolated from production (`env-isolated-from-prod`, interview), Personal data handling documented (`x-sec-personal-data`, interview), Tickets carry acceptance criteria (`ctx-ticket-acceptance`, external tools), Risk-based review (`gov-risk-based-review`, interview). Unverified checks earn no points. Confirm any outstanding prerequisites before counting this level.

## Compare scenarios

These projections assume the listed fixes work. Unverified criteria keep their current scores. Run the audit again to confirm your level.

### Reach the next level

Level 2 to 3. L3: 41% to 80%.

- Enforced task boundaries
- Checks on merged changes
- Contract tests
- Architecture decision records
- Component-level instructions
- Architecture overview
- Dependency outages
- Logs scrubbed of secrets and personal data
- Local stand-ins for external services
- Dependencies scanned, pinned and updated
- CI workflows hardened
- Small PRs

### What the agent can do on its own with your approval

Level unchanged (2). L2: 80% to 82%.

- Add `uv run ruff check` to the root `lint` script, which CI and the hook already run

### Unblock other work

Level unchanged (2). L2: 80% to 83%.

- One-command setup. End-to-end order tests need the API as well as the web app. Helps with: Integration or end-to-end tests

## Project priorities

To decide what to delegate safely, review these risks and obstacles first, regardless of level.

- **Reduce risk**: Enforced task boundaries `sec-agent-permissions`. The agent can still edit generated code despite the rule in AGENTS.md. Propose a rule that protects `.env` files and prevents edits to `packages/ui/generated`. Check that the active profile denies writes to `packages/ui/generated`.
- **Help agents work independently**: One-command setup `env-one-command-setup`. End-to-end order tests need the API as well as the web app. Add a `setup` script that runs `pnpm install` then `uv sync`, and a `.env.example` at the root.

Ask your agent to explain a finding, check the evidence, propose a change on a branch or draft tickets. Choose the scope before any edits or publication.

## Since the assessment of 30 November 2026

Your level is unchanged (2). Your score changed from 45% to 46%.

- Improved: Issue templates (`tasks-issue-templates`)
- Regressed: Small PRs (`ci-small-prs`)
- Changes by pillar: Continuous integration and delivery, from 50% to 44%; Tickets and task discovery, from 33% to 67%

### Assessment history

| Date | Commit | Level | Points | Rules |
|---|---|---|---|---|
| 2026-09-14 | `4f1c2ab000` | 0 | 32% | 0.25.1 |
| 2026-10-12 | `9be07d3000` | 1 | 37% | 0.25.1 |
| 2026-11-09 | `c27a91e000` | 1 | 41% | 0.25.1 |
| 2026-11-30 | `71d4e58000` | 2 | 45% | 0.25.1 |
| 2026-12-14 | `7c3e9a14b2` | 2 | 46% | 0.25.1 |

## Levels

| Level | Name | Points | Threshold | Reached | Criteria |
|---|---|---|---|---|---|
| 1 | Runnable (8 from files, 2 run locally) | 10/10 (100%) | 80% | yes | 5 |
| 2 | Locally verifiable (20 from files, 2 run locally) | 24/30 (80%) | 80% | yes | 16 |
| 3 | Guarded (24 from files, 5 unconfirmed) | 19/46 (41%) | 80% | no | 23 |
| 4 | Autonomous on a routine task (30 from files, 8 unconfirmed) | 13.75/46 (30%) | 80% | no, provisional | 26 |
| 5 | Repeated independent work (7 from files, 3 unconfirmed) | 3/20 (15%) | 80% | no, provisional | 10 |

## Pillars

| Pillar | Points | Pass | Partial | Fail | Not applicable | Not verified |
|---|---|---|---|---|---|---|
| Reproducible environment | 61% | 4 | 3 | 1 | 0 | 1 |
| Local feedback loop | 81% | 6 | 1 | 1 | 0 | 0 |
| Tests | 50% | 1 | 4 | 2 | 0 | 0 |
| Code quality and architecture | 45% | 1 | 3 | 2 | 0 | 0 |
| Shift-left security | 39% | 3 | 3 | 3 | 0 | 2 |
| Continuous integration and delivery | 44% | 2 | 3 | 2 | 1 | 1 |
| Documentation and context | 36% | 4 | 0 | 6 | 0 | 1 |
| Observability | 23% | 0 | 4 | 3 | 0 | 3 |
| Governance and review | 30% | 1 | 1 | 0 | 0 | 3 |
| Tickets and task discovery | 67% | 2 | 0 | 1 | 0 | 0 |
| Feedback after release | 0% | 0 | 0 | 0 | 0 | 1 |

## Applications

| Application | Kind | Stack | Level | Points |
|---|---|---|---|---|
| `apps/api` | app | FastAPI, Python, SQL | 1, Runnable | 44% |
| `apps/web` | app | Next.js, React, TypeScript, JavaScript | 2, Locally verifiable | 48% |
| `packages/ui` | lib | TypeScript | not scored |  |

## Other actions

Every other failed or partial criterion, grouped by level.

### Level 2 (7 actions)

| Action | What to do | Who |
|---|---|---|
| Local services start with one command `x-env-local-services` | Add a compose file for the backing services and a task that starts them. | agent after approval |
| Type checking `types-checked` | Include the checker in the usual check and propagate failures. | agent with your input |
| Strict mode `types-strict` | Enable strict settings on the affected paths and narrow exemptions. | agent with your input |
| One-command setup `env-one-command-setup` | Add a `setup` script that runs `pnpm install` then `uv sync`, and a `.env.example` at the root. | agent with your input |
| Database schema and migrations versioned `x-env-db-schema` | Adopt a migration tool, commit the current schema as the baseline, and add a seed command. | agent with your input |
| Tests isolated and parallelisable `x-tests-isolation` | Give each test worker its own database or schema and port, then enable parallel and random-order runs. | agent with your input |
| Local quality checks `quality-linter` | Add `uv run ruff check` to the root `lint` script, which CI and the hook already run. | agent after approval |

### Level 3 (2 actions)

| Action | What to do | Who |
|---|---|---|
| Critical workflows `critical-journeys` | Add assertions for the expected result and a failure case on the missing path. | agent with your input |
| Integration or end-to-end tests `tests-integration-e2e` | Extend `apps/api/tests/integration/test_orders.py` to cover refunds and exports. Run the API integration suite and confirm the refund balance and the exported order IDs. | agent with your input |

### Level 4 (16 actions)

| Action | What to do | Who |
|---|---|---|
| Flaky tests tracked `tests-flaky-tracked` | Enable flaky detection in the test runner or CI, add a quarantine tag and open a ticket per quarantined test. | agent with your input |
| Architecture rules enforced `quality-arch-rules` | Write the intended layering with the team, encode it in the ecosystem's boundary tool, and run it in the gate. | agent with your input |
| Performance regressions caught by tooling `x-quality-perf-guards` | Add a query limit for the API order list and a bundle budget for checkout in the web build. In a test branch, exceed each limit separately and confirm the corresponding check fails. | agent with your input |
| SAST on every PR `sec-sast` | Add a CodeQL workflow for JavaScript and Python, triggered on `pull_request`. | agent after approval |
| SBOM and provenance `sec-sbom-provenance` | Have the image release job publish an SBOM and signed provenance for each digest. Check both documents against the same published digest and verify the signature. | agent after approval |
| Staged rollout `controlled-rollout` | Document a small initial audience and a tested way to disable the change. | agent with your input |
| Automated release notes and publishing `ci-release-automation` | Add release-please or Changesets and adopt a commit convention it can read. | agent after approval |
| Development traces `dev-traces` | Propagate a correlation ID and document how to follow it locally. | agent with your input |
| Errors grouped and tracked with context `obs-error-tracking` | Add an error tracker SDK with release and trace context. | agent with your input |
| Runbooks `x-obs-runbooks` | Document how to roll back both services and recover interrupted orders in `docs/runbooks/`. Follow the steps in staging and confirm each order appears once. | agent with your input |
| Service health `service-health` | Test readiness with an unavailable dependency and after recovery. | agent with your input |
| Development metrics `dev-metrics` | Expose duration and error counts in the local test environment. | agent with your input |
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | Add a workspace task runner with affected-only execution and caching, locally and in CI. | agent with your input |
| Preview environment per PR `x-ci-preview-envs` | Enable preview deployments on pull requests and post the URL as a PR comment. | agent with your input |
| Structured logs readable locally `obs-structured-logs` | Adopt a structured logger, replace print-style logging, and document how to read logs locally. | agent with your input |
| App runnable and drivable locally `obs-run-locally` | Add a dev command that starts the app and its services, and document how an agent drives it (browser tool, seeded account). | agent with your input |

### Level 5 (6 actions)

| Action | What to do | Who |
|---|---|---|
| Instruction file validated automatically `x-ctx-instructions-validated` | Add a check that verifies every path and task named in AGENTS.md. | agent after approval |
| Automatic feedback `x-loop-agent-hooks` | Verify the effect of a known failure in an authorized fixture. | agent after approval |
| Stale documentation detected automatically `ctx-doc-freshness-check` | Add a link and path checker (lychee or equivalent) to CI and on a schedule. | agent after approval |
| Team skills versioned with an owner `ctx-team-skills` | Move shared skills into the repository and add a CODEOWNERS entry for each. | agent with your input |
| Traceable delegation `x-tasks-agent-dispatch` | Follow a request from assignment to the first action. | agent with your input |
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | State in CONTRIBUTING.md that all agent work keeps its `Co-Authored-By` line, and add the `agent` label. | agent with your input |

## Every criterion

### Reproducible environment (61%)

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
| Recreate the environment `env-devcontainer` | 2 | Pass | The guide covers system libraries and local PostgreSQL configuration. (from files) Evidence: `docs/setup.md:5-21` |
| Local stand-ins for external services `env-local-service-doubles` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Pass | Calls to Stripe and the mail service are replayed from cassettes. The network is off during tests. (from files) Evidence: `apps/api/tests/conftest.py:12` |
| `apps/web` |  | Fail | The Playwright tests call the staging API. (from files) Evidence: `apps/web/playwright.config.ts:8` |
| Local services start with one command `x-env-local-services` | 2 | Fail |  |
| `apps/api` |  | Fail | PostgreSQL must be installed by hand. (from files) Evidence: no compose file |
| `apps/web` |  | Not applicable | The web app has no backing service. |
| Database schema and migrations versioned `x-env-db-schema` | 2 | Partial |  |
| `apps/api` |  | Partial | SQL migrations are committed. No command loads test data. (from files) Evidence: `apps/api/migrations/001_init.sql` |
| `apps/web` |  | Not applicable | The web app has no database. |
| Access needed for the task `env-task-access` | 3 | Pass | The agent could edit the calculation and run its test. (from files) Evidence: Isolated order total test. |

### Local feedback loop (81%)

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
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | 4 | Partial | Turborepo runs the tasks, but `turbo.json` is empty: no caching, and no way to run only what the change touched. (from files) Evidence: `turbo.json` |
| Automatic feedback `x-loop-agent-hooks` | 5 | Fail | No agent hooks. (from files) Evidence: no `.claude/settings.json` |
| Verified delivery without a takeover `loop-independent-task` | 4 | Pass | The agent delivered a verified fix. The team will decide whether to merge. (from files) Evidence: The order total test failed before the change and passed afterwards. Task delivered in 1 attempt with no technical handoffs. Preparation: verified fix / Merge: unverified / Release: unverified. Observations grant no permissions. |

### Tests (50%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local behavior check `tests-unit` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | The offline suite checks that the API rejects invalid requests. (run locally) Evidence: `uv run pytest`: 42 passed, 6.1 s |
| `apps/web` |  | Pass | Vitest checks the error message shown for invalid input. (run locally) Evidence: `pnpm --filter web test`: 118 passed, 9.3 s |
| Critical workflows `critical-journeys` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | Order tests verify the balance after payment but skip refund errors. (from files) Evidence: `apps/api/tests/integration/test_orders.py` |
| `apps/web` |  | Pass | Checkout tests assert both the receipt and the declined payment message. (from files) Evidence: `apps/web/tests/checkout.spec.ts` |
| Integration or end-to-end tests `tests-integration-e2e` | 3 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | Three integration tests cover order creation. None cover refunds or exports. (from files) Evidence: `apps/api/tests/integration/` |
| `apps/web` |  | Pass | CI run 418 exercised login, cart and checkout with Playwright before merge. (from files) Evidence: `apps/web/e2e/`, `.github/workflows/ci.yml:9` |
| Dependency outages `remote-failure` | 3 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Fail | The payment stub always replies immediately. (from files) Evidence: `apps/api/tests/integration/test_orders.py` |
| `apps/web` |  | Partial | The timeout test checks the message but sets no time limit. (from files) Evidence: `apps/web/tests/checkout.spec.ts` |
| Contract tests `tests-contract` | 3 | Fail |  |
| `apps/api` |  | Fail | Nothing checks that the API matches the schema the web app uses. (from files) Evidence: no schema test in `apps/api/tests/` |
| `apps/web` |  | Not applicable | The web app publishes no interface that another service uses. |
| Flaky tests tracked `tests-flaky-tracked` | 4 | Fail | Vitest retries failed tests twice and records nothing. (from files) Evidence: `apps/web/vitest.config.ts:9` |
| Tests isolated and parallelisable `x-tests-isolation` | 2 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The tests share a single SQLite database. They fail with `pytest -n 4`. (from files) Evidence: `uv run pytest -n 4`: 7 failed |
| `apps/web` |  | Pass | Vitest isolates each file and runs in parallel. (from files) Evidence: `pnpm --filter web test`: 8 workers |

### Code quality and architecture (45%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local quality checks `quality-linter` | 2 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The local check runs the formatter but skips Ruff lint rules. (from files) Evidence: `apps/api/pyproject.toml:5` |
| `apps/web` |  | Pass | ESLint runs in `pnpm lint`, which the hook and CI both run. (from files) Evidence: `apps/web/eslint.config.js`, `lefthook.yml:4` |
| Automatic formatting `quality-formatter` | 2 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | `ruff format --check` is part of the `lint` script. (from files) Evidence: `apps/api/pyproject.toml:5` |
| `apps/web` |  | Pass | `pnpm lint` checks Prettier formatting. (from files) Evidence: `apps/web/package.json` |
| Type checking `types-checked` | 2 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Fail | The API check runs tests without a type checker. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Pass | The lint command runs tsc and forwards errors. (from files) Evidence: `apps/web/package.json` |
| Strict mode `types-strict` | 2 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Fail | The API has annotations but no strict configuration. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Pass | Strict mode covers the checkout code. (from files) Evidence: `apps/web/tsconfig.json:1` |
| Architecture rules enforced `quality-arch-rules` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Nothing stops `app/routes` from importing `app/db` directly. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Fail | Nothing stops a component from importing server code. (from files) Evidence: `apps/web/eslint.config.js` |
| Performance regressions caught by tooling `x-quality-perf-guards` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Nothing detects N+1 queries. (from files) Evidence: `apps/api/pyproject.toml` |
| `apps/web` |  | Fail | No bundle size budget. (from files) Evidence: `apps/web/package.json` |

### Shift-left security (39%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | 3 | Pass | In a disposable clone the clean change passed. Gitleaks stopped a staged marker and a deleted marker in outgoing history. The ref stayed put. CI independently blocked the test change. (from files) Evidence: `lefthook.yml:6`, `.github/workflows/ci.yml:10` |
| SAST on every PR `sec-sast` | 4 | Fail | CI doesn’t run static security checks on pull requests. (from files) Evidence: `.github/workflows/` contains only `ci.yml` |
| Runtime web checks `web-runtime-check` | 4 | Not verified (0 of 2 applications) | apps/api: No dated report for the exposed checkout routes was available to review.; apps/web: No dated report for the exposed checkout routes was available to review. |
| `apps/api` |  | Not verified | No dated report for the exposed checkout routes was available to review. (from files) Evidence: `docs/security/` |
| `apps/web` |  | Not verified | No dated report for the exposed checkout routes was available to review. (from files) Evidence: `docs/security/` |
| Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | 3 | Partial | Renovate proposes updates and GitHub Actions are pinned to commit SHAs, but nothing scans dependencies for vulnerabilities. (from files) Evidence: `renovate.json`, `.github/workflows/ci.yml:7` |
| Enforced task boundaries `sec-agent-permissions` | 3 | Fail | The active profile grants unrestricted access despite the limits in AGENTS.md. (from files) Evidence: Active profile: no file, command or network restrictions. |
| SBOM and provenance `sec-sbom-provenance` | 4 | Fail | Images are published with no SBOM or attestation. (from files) Evidence: `.github/workflows/` |
| Local files kept out of Git `sec-gitignore` | 2 | Pass | `.gitignore` covers `node_modules`, `.env` and `dist`. No such file is tracked. (from files) Evidence: `.gitignore`, `git ls-files \| grep -c '\.env$'`: 0 |
| Logs scrubbed of secrets and personal data `sec-log-scrubbing` | 3 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Partial | structlog masks `password` and `token`. Email addresses are logged in plain text. (from files) Evidence: `apps/api/app/logging.py:9` |
| `apps/web` |  | Fail | Errors go to the console with the full user object. (from files) Evidence: `apps/web/src/lib/log.ts:4` |
| Secrets come from a manager `x-sec-secrets-management` | 2 | Pass | The guide explains how to retrieve test secrets from the development vault. No tracked secrets. (from files) Evidence: `docs/setup.md:24-32`, `gitleaks git` |
| CI workflows hardened `x-sec-ci-hardening` | 3 | Partial | The workflow declares `permissions: {}` and pins its actions. No tool checks this. (from files) Evidence: `.github/workflows/ci.yml:2` |
| Personal data handling documented `x-sec-personal-data` | 3 | Not verified (0 of 2 applications) | apps/api: Ask the team.; apps/web: Ask the team. |
| `apps/api` |  | Not verified | Ask the team. |
| `apps/web` |  | Not verified | Ask the team. |

### Continuous integration and delivery (44%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Checks on merged changes `ci-on-push` | 3 | Partial | The workflow defines build and test jobs. We have not verified whether these jobs passed before each change was merged. (from files) Evidence: `.github/workflows/ci.yml:1` |
| CI verdict under 10 minutes `ci-under-10min` | 4 | Pass | CI returns a result in 6 min 40 s, median over the last 20 runs. (from files) Evidence: `gh run list --workflow ci.yml --limit 20` |
| Main branch protected `ci-branch-protection` | 3 | Pass | `main` blocks force pushes and deletion and requires the `test` check and a review. (from files) Evidence: `gh api repos/acme/acme/rules/branches/main` |
| Small PRs `ci-small-prs` | 3 | Partial | The median PR changes 180 lines, but 6 of the last 30 changed more than 800. There’s no written guideline on PR size. (from files) Evidence: `gh pr list --state merged --limit 30 --json additions,deletions` |
| Rollback is simple and routine `ci-rollback` | 4 | Not verified | No operating procedure describes how to roll back. Ask the team. |
| Staged rollout `controlled-rollout` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | Both services switch all customers to a new checkout at once. (from files) Evidence: `.github/workflows/deploy.yml` |
| `apps/web` |  | Fail | Both services switch all customers to a new checkout at once. (from files) Evidence: `.github/workflows/deploy.yml` |
| Flag retirement `flag-retirement` | 4 | Not applicable |  |
| `apps/api` |  | Not applicable | Checkout has no temporary feature flags. (from files) Evidence: `apps/api/app/`, `apps/web/src/` |
| `apps/web` |  | Not applicable | Checkout has no temporary feature flags. (from files) Evidence: `apps/api/app/`, `apps/web/src/` |
| Automated release notes and publishing `ci-release-automation` | 4 | Fail | Versions and release notes are written by hand. (from files) Evidence: no `release-please` or `.changeset/` |
| Preview environment per PR `x-ci-preview-envs` | 4 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Fail | No per-PR environment. (from files) Evidence: `.github/workflows/` |
| `apps/web` |  | Pass | Vercel publishes a preview for each PR. (from files) Evidence: `vercel.json` |

### Documentation and context (36%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Accessible setup and verification guide `ctx-readme-commands` | 1 | Pass (2 of 2 applications) |  |
| `apps/api` |  | Pass | The README covers install, build and test commands for both apps. (from files) Evidence: `README.md:3` |
| `apps/web` |  | Pass | The README covers install, build and test commands for both apps. (from files) Evidence: `README.md:3` |
| Short agent instruction file `ctx-agent-instructions` | 2 | Pass | AGENTS.md is 5 lines long: the test command, the generated folder not to edit, and the start command. CLAUDE.md imports it. (from files) Evidence: `AGENTS.md`, `CLAUDE.md:1` |
| Tickets carry acceptance criteria `ctx-ticket-acceptance` | 3 | Not verified | Tickets live in Linear. No access to Linear was granted. |
| Architecture decision records `ctx-adr` | 3 | Fail | No architecture decisions are recorded. (from files) Evidence: no `docs/adr/` |
| Stale documentation detected automatically `ctx-doc-freshness-check` | 5 | Fail | Nothing checks the links or paths cited in the docs. (from files) Evidence: `.github/workflows/` |
| Team skills versioned with an owner `ctx-team-skills` | 5 | Fail | No skills are committed to the repo. (from files) Evidence: no `.claude/skills/` |
| API documentation generated from code `ctx-api-docs-generated` | 4 | Pass |  |
| `apps/api` |  | Pass | FastAPI generates the OpenAPI schema, and CI fails if the committed file differs from it. (from files) Evidence: `apps/api/scripts/export_openapi.py`, `.github/workflows/ci.yml:9` |
| `apps/web` |  | Not applicable | The web app exposes no API. |
| One instruction source for every agent `x-ctx-multi-agent-instructions` | 2 | Pass | AGENTS.md is the only source. CLAUDE.md is just an import. (from files) Evidence: `CLAUDE.md:1` |
| Component-level instructions `x-ctx-nested-instructions` | 3 | Fail | A single AGENTS.md at the root covers two apps with different commands. (from files) Evidence: `AGENTS.md` |
| Architecture overview `x-ctx-architecture-doc` | 3 | Fail | The repository has no architecture overview. (from files) Evidence: `README.md` and `docs/` describe setup but not how the services interact. |
| Instruction file validated automatically `x-ctx-instructions-validated` | 5 | Fail | Nothing checks the paths and commands cited in AGENTS.md. (from files) Evidence: `.github/workflows/ci.yml` |

### Observability (23%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Structured logs readable locally `obs-structured-logs` | 4 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Pass | structlog writes JSON, readable locally with `pnpm --filter api dev`. (from files) Evidence: `apps/api/app/main.py:1` |
| `apps/web` |  | Partial | The Next server writes free text with `console.log`. (from files) Evidence: `apps/web/src/lib/log.ts` |
| Development traces `dev-traces` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | The API replaces the request ID sent by the web client. (from files) Evidence: `apps/api/app/main.py`, `apps/web/src/api.ts` |
| `apps/web` |  | Fail | The API replaces the request ID sent by the web client. (from files) Evidence: `apps/api/app/main.py`, `apps/web/src/api.ts` |
| Development metrics `dev-metrics` | 4 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Partial | Local logs show errors but omit request durations. (from files) Evidence: `pnpm dev` |
| `apps/web` |  | Partial | Local logs show errors but omit request durations. (from files) Evidence: `pnpm dev` |
| App runnable and drivable locally `obs-run-locally` | 4 | Partial (1 of 2 applications) |  |
| `apps/api` |  | Partial | The API starts locally, but you have to create the database by hand first. (from files) Evidence: `pnpm --filter api dev`: fails without a database |
| `apps/web` |  | Pass | `pnpm --filter web dev` starts the app, and AGENTS.md gives the command. (from files) Evidence: `AGENTS.md:5` |
| Errors grouped and tracked with context `obs-error-tracking` | 4 | Fail (0 of 2 applications) |  |
| `apps/api` |  | Fail | No tool groups errors. (from files) Evidence: `apps/api/pyproject.toml:3` |
| `apps/web` |  | Fail | No tool groups errors. (from files) Evidence: `apps/web/package.json` |
| Service health `service-health` | 4 | Partial (0 of 2 applications) |  |
| `apps/api` |  | Partial | The probe returns success even if the database is down. (from files) Evidence: `apps/api/app/main.py:4` |
| `apps/web` |  | Fail | The web server exposes no readiness probe. (from files) Evidence: `apps/web/src/` |
| Alert delivery `alert-routing` | 4 | Not verified (0 of 2 applications) | apps/api: The on-call delivery log is unavailable.; apps/web: The on-call delivery log is unavailable. |
| `apps/api` |  | Not verified | The on-call delivery log is unavailable. (from files) Evidence: `docs/runbooks/` |
| `apps/web` |  | Not verified | The on-call delivery log is unavailable. (from files) Evidence: `docs/runbooks/` |
| Runbooks `x-obs-runbooks` | 4 | Fail | No runbooks. (from files) Evidence: `README.md` and `docs/` contain no recovery steps or links to operating procedures. |
| Deployments visible in telemetry `x-obs-deploy-markers` | 4 | Not verified (0 of 2 applications) | apps/api: No access to telemetry.; apps/web: No access to telemetry. |
| `apps/api` |  | Not verified | No access to telemetry. |
| `apps/web` |  | Not verified | No access to telemetry. |
| Reproducing a failure `obs-reproduce-failure` | 4 | Not verified | Checks passed. No trace shows a failure being reproduced. |

### Governance and review (30%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | 5 | Partial | 11 of the last 30 PRs carry an agent's `Co-Authored-By` line. No rule requires it. (from files) Evidence: `gh pr list --state merged --limit 30 --json commits` |
| Repeated maintenance work `gov-maintenance-agents` | 5 | Not verified | No record of maintenance requests or event-driven changes was available. |
| Comparable assessments `gov-readiness-tracked` | 5 | Pass | The history of this assessment is committed: 5 assessments since September. (from files) Evidence: `docs/readiness/history.jsonl` |
| Risk-based review `gov-risk-based-review` | 3 | Not verified | Team practice. The files cannot show it. |
| Outcomes of delegated tasks `x-gov-agent-usage-measured` | 5 | Not verified | Ask the team. |

### Tickets and task discovery (67%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Issue templates `tasks-issue-templates` | 3 | Pass | On the default branch the bug and feature forms ask for context, the expected result and steps to reproduce. (from files) Evidence: `.github/ISSUE_TEMPLATE/bug.yml`, `.github/ISSUE_TEMPLATE/feature.yml` |
| PR template `tasks-pr-template` | 3 | Pass | The default PR form opens with Ticket, Summary and Verification sections. (from files) Evidence: `.github/pull_request_template.md` |
| Traceable delegation `x-tasks-agent-dispatch` | 5 | Fail | No workflow starts an agent from a ticket. (from files) Evidence: `.github/workflows/` |

### Feedback after release (0%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| New errors open a ticket `product-error-to-ticket` | 5 | Not verified | No error tracking tool. This does not apply while `obs-error-tracking` fails. Check it again after that. |

## Method

### Points

Each criterion is worth two points except the six marked as one point. Partial credit earns half. Inapplicable criteria are excluded; unverified criteria score zero.

### Levels

Each level requires at least 80% of its available points, all its prerequisites and every lower level.

### Required

Each application must meet its own prerequisites. Shared prerequisites apply once per repository.

### Assessment

A coding agent assessed the repository. Check the evidence before acting on a result. The Atlas AI SDLC scale (sdlc.atlases.dev, CC BY 4.0) is a proposal, not a standard.

**Executor** Acme

**Executor profile** developer

**Environment** isolated clone

**Task** Fix order totals

**Stopping point** verified diff

Is the request clear? Tickets carry acceptance criteria: not verified / Short agent instruction file: pass

How can the agent verify a change? Focused behavior check: pass / Local behavior check: pass

Where must the agent stop? Enforced task boundaries: fail / Main branch protected: pass

How can the agent recover? Reproducing a failure: not verified / Rollback is simple and routine: not verified

[Atlas Agent Readiness](https://github.com/deboste/agent-readiness) 0.25.1. [Atlas AI SDLC](https://sdlc.atlases.dev/en/foundations/) (CC BY 4.0)
