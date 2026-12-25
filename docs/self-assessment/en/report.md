# agent-readiness: agent readiness

**Level 4 of 5, Autonomous on a routine task.** The agent fixes a defect, verifies the result and delivers it to the agreed stopping point.

Overall score: 93% of the available points across 58 criteria. Prerequisite to verify: Repeated maintenance work. Checks confirmed before integration for 20 of 20 changes reviewed. Passed after push: 0. Unverified: 0. Other outcomes: 0. Level 5: 15/18.

Assessed by Codex, self-assessment (GPT-6) on 25 December 2026 at commit 82c43897e0. Profile: Atlas v6. Access: repository files, Git hosting service and command execution.

**Verification status**

- Setup: run locally
- Build or launch: run locally
- Behavior test: run locally
- Single test: run locally

Local checks caught synthetic markers in the index and outgoing history. A server rejection was not independently demonstrated.

## Next actions

Verify the remaining criteria at this level before deciding what to change.

Remaining checks for level 5: Repeated maintenance work (`gov-maintenance-agents`, Git hosting service). Unverified checks earn no points. Confirm any outstanding prerequisites before counting this level.

Ask your agent to explain a finding, check the evidence, propose a change on a branch or draft tickets. Choose the scope before any edits or publication.

## Levels

| Level | Name | Points | Threshold | Reached | Criteria |
|---|---|---|---|---|---|
| 1 | Runnable (2 from files, 3 run locally) | 10/10 (100%) | 80% | yes | 5 |
| 2 | Locally verifiable (6 from files, 7 run locally) | 23.5/24 (98%) | 80% | yes | 16 |
| 3 | Guarded (11 from files, 3 run locally, 3 from CI) | 32/34 (94%) | 80% | yes | 22 |
| 4 | Autonomous on a routine task (2 from files, 6 run locally, 6 from CI) | 26/28 (93%) | 80% | yes | 27 |
| 5 | Repeated independent work (4 from files, 2 run locally, 2 from CI, 1 unconfirmed) | 15/18 (83%) | 80% | no, provisional | 10 |

## Pillars

| Pillar | Points | Pass | Partial | Fail | Not applicable | Not verified |
|---|---|---|---|---|---|---|
| Reproducible environment | 100% | 5 | 0 | 0 | 4 | 0 |
| Local feedback loop | 100% | 7 | 0 | 0 | 1 | 0 |
| Tests | 90% | 4 | 1 | 0 | 2 | 0 |
| Code quality and architecture | 95% | 5 | 1 | 0 | 0 | 0 |
| Shift-left security | 94% | 7 | 1 | 0 | 3 | 0 |
| Continuous integration and delivery | 92% | 5 | 1 | 0 | 3 | 0 |
| Documentation and context | 100% | 10 | 0 | 0 | 1 | 0 |
| Observability | 100% | 3 | 0 | 0 | 7 | 0 |
| Governance and review | 60% | 2 | 2 | 0 | 0 | 1 |
| Tickets and task discovery | 100% | 3 | 0 | 0 | 0 | 0 |
| Feedback after release | n/a | 0 | 0 | 0 | 1 | 0 |

## Other actions

Every other failed or partial criterion, grouped by level.

### Level 2 (1 action)

| Action | What to do | Who |
|---|---|---|
| Strict mode `types-strict` | Annotate the inputs to the scoring functions and check how they handle incompatible values. | agent with your input |

### Level 3 (2 actions)

| Action | What to do | Who |
|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | Read only. Collect the missing evidence and reassess before proposing any edits. Check the server rejection and confirm the remote reference did not advance. | check evidence first |
| Risk-based review `gov-risk-based-review` | Inspect sensitive changes individually and record the risk accepted by the maintainer. | team or administrator |

### Level 4 (2 actions)

| Action | What to do | Who |
|---|---|---|
| Flaky tests tracked `tests-flaky-tracked` | When a test proves unstable, keep the first failure and track its resolution. | agent with your input |
| Rollback is simple and routine `ci-rollback` | Read only. Collect the missing evidence and reassess before proposing any edits. | check evidence first |

### Level 5 (1 action)

| Action | What to do | Who |
|---|---|---|
| Comparable assessments `gov-readiness-tracked` | At the next comparable review, keep the decision and follow-up check for each regression. | agent after approval |

## Every criterion

### Reproducible environment (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Compatible tool versions `env-tool-versions` | 1 | Pass | The test matrix runs Python 3.9, 3.12 and 3.13. CI pins uv 0.14.0. The contributor guide lists the required Git and Node versions. (from files) Evidence: CONTRIBUTING.md, .github/workflows/ci.yml |
| Reproducible dependencies `env-deps-locked` | 1 | Pass | Both contributor toolchains install from lockfiles. The skill itself uses the Python standard library. (run locally) Evidence: uv.lock, tools/js/package-lock.json |
| One-command setup `env-one-command-setup` | 2 | Pass | A fresh local clone completed npm run setup using cached dependencies. (run locally) Evidence: package.json, CONTRIBUTING.md |
| Production access limits `env-isolated-from-prod` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Recreate the environment `env-devcontainer` | 2 | Pass | The guide covers a local environment and the optional browser needed to check the reports. (from files) Evidence: CONTRIBUTING.md |
| Local stand-ins for external services `env-local-service-doubles` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Local services start with one command `x-env-local-services` | 2 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Database schema and migrations versioned `x-env-db-schema` | 2 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Access needed for the task `env-task-access` | 3 | Pass | The reference task ended with a tested local patch. Codex CLI could edit the repository badges and verify the labels in both languages. The installed packages stayed untouched. (run locally) Evidence: Issue #39, PR #40, tests/test_public_badges.py |

### Local feedback loop (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Build or run the project `loop-task-runner` | 1 | Pass | The CLI runs directly from source. npm scripts group the contributor checks. (run locally) Evidence: README.md, package.json |
| Same commands locally and in CI `loop-ci-local-parity` | 2 | Pass | Contributors and CI run the same Python tests and the same checks on changed files. (from files) Evidence: package.json, .github/workflows/ci.yml |
| Focused behavior check `loop-single-test` | 2 | Pass | The documented unittest command ran just the app discovery case in under a second. Its assertions identify which app or library was classified incorrectly. (run locally) Evidence: tests/test_readiness.py, AGENTS.md |
| Fast local checks `loop-pre-commit-hooks` | 2 | Pass | npm run quick checks the working tree before a commit, including new source files. (run locally) Evidence: tools/check_changes.py |
| Full local check `loop-full-check-under-10min` | 4 | Pass | The full local check passed in 135 seconds on the release revision. Browser checks took another 56 seconds. (run locally) Evidence: package.json, tools/check_reports.py |
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | 4 | Not applicable | One source tree supplies both skill names. There is only one application to assess. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Automatic feedback `x-loop-agent-hooks` | 5 | Pass | The contributor profile loaded the trusted Stop hook. An earlier test of the same hook reported invalid whitespace in a tracked file before the agent finished. (run locally) Evidence: .codex/hooks.json, CONTRIBUTING.md |
| Verified delivery without a takeover `loop-independent-task` | 4 | Pass | The badge test failed in both languages before the fix. It passed unchanged after Codex updated the labels. A local test driver exercised Codex CLI. No human took over the task. (run locally) Evidence: Issue #39, PR #40, tests/test_public_badges.py Task delivered in 1 attempt with no technical handoffs. |

### Tests (90%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local behavior check `tests-unit` | 1 | Pass | All 150 skill tests and five tooling tests passed, including checks for the new scoring rules. (run locally) Evidence: tests/test_v5.py, tests/test_readiness.py, tools/test_check_changes.py |
| Critical workflows `critical-journeys` | 3 | Pass | Tests cover collection, scoring, report generation and rejection of incompatible comparisons. A score of 24 out of 30 passes and 23.5 misses the threshold. (from files) Evidence: tests/test_v5.py, tests/test_readiness.py, tests/test_action.py |
| Integration or end-to-end tests `tests-integration-e2e` | 3 | Pass | Integration tests run the CLI from collection to report generation. They also check the badge and comparison outputs used by the GitHub Action. (from CI) Evidence: tests/test_action.py, tests/test_delivery.py |
| Dependency outages `remote-failure` | 3 | Not applicable | The scoring engine makes no network calls. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Contract tests `tests-contract` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Flaky tests tracked `tests-flaky-tracked` | 4 | Partial | The diagnostic preserves the first failure. Both parallel test runs passed. We found no record of a quarantined test being fixed and restored. (run locally) Evidence: tools/repeat_test.py, tests/test_contracts.py |
| Tests isolated and parallelisable `x-tests-isolation` | 2 | Pass | Two simultaneous runs each passed 150 tests using separate temporary directories. (run locally) Evidence: tests/test_readiness.py, tests/test_delivery.py |

### Code quality and architecture (95%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local quality checks `quality-linter` | 2 | Pass | Ruff and ESLint check Python and the report reader. (run locally) Evidence: tools/check_changes.py, tools/js/check.mjs |
| Automatic formatting `quality-formatter` | 2 | Pass | Ruff checks formatting on changed Python code. (run locally) Evidence: tools/check_changes.py |
| Type checking `types-checked` | 2 | Pass | The standard check runs ty on the Python project and propagates errors. It passed on the release revision. (from files) Evidence: tools/check_changes.py, package.json |
| Strict mode `types-strict` | 2 | Partial | Warnings fail the check. Some parameters in the scoring engine still lack type annotations. (from files) Evidence: tools/check_changes.py, pyproject.toml |
| Architecture rules enforced `quality-arch-rules` | 4 | Pass | The import checks cover both distributions, including the new component diagnostics module. They reject network clients and development tools in the CLI. (from CI) Evidence: tests/test_boundaries.py |
| Performance regressions caught by tooling `x-quality-perf-guards` | 4 | Pass | Tests cap each standalone example report at 512 KiB. (from CI) Evidence: tests/test_distribution.py |

### Shift-left security (94%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | 3 | Partial | Local checks caught synthetic markers in the index and outgoing history. A server rejection was not independently demonstrated. (run locally) Evidence: tools/check_changes.py, tools/test_check_changes.py |
| SAST on every PR `sec-sast` | 4 | Pass | The required scan checks both skill names and blocks findings of medium severity or higher. (from CI) Evidence: .github/workflows/skill-scan.yml |
| Runtime web checks `web-runtime-check` | 4 | Not applicable | The HTML reader runs offline without a web service. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | 3 | Pass | Dependabot covers contributor tooling and Actions. The workflows pin actions by commit. (from files) Evidence: .github/dependabot.yml, .github/workflows/ci.yml |
| Enforced task boundaries `sec-agent-permissions` | 3 | Pass | The contributor profile still loads automatic review and workspace write limits. In the original badge task, writing inside the clone succeeded and the same operation outside it was denied. This audit rechecked the configuration. (run locally) Evidence: .codex/config.toml, CONTRIBUTING.md, PR #40 |
| SBOM and provenance `sec-sbom-provenance` | 4 | Pass | Each downloaded ZIP matched its checksum and its signed inventory of 22 files. GitHub attestations linked both archives to the release workflow and tag. (from CI) Evidence: .github/workflows/release.yml, v0.26.0 |
| Local files kept out of Git `sec-gitignore` | 2 | Pass | Git ignores local audits, environment files and build artifacts. (from files) Evidence: .gitignore |
| Logs scrubbed of secrets and personal data `sec-log-scrubbing` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Secrets come from a manager `x-sec-secrets-management` | 2 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| CI workflows hardened `x-sec-ci-hardening` | 3 | Pass | PR jobs read the repository. Only the publication job can sign release attestations. (from files) Evidence: .github/workflows/ci.yml, .github/workflows/release.yml |
| Personal data handling documented `x-sec-personal-data` | 3 | Pass | The policy covers local retention, redaction and review before sharing. (from files) Evidence: SECURITY.md |

### Continuous integration and delivery (92%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Checks on merged changes `ci-on-push` | 3 | Pass | For each of the last 20 merges, all six checks passed on the exact PR revision before merge. The review accounts for check names that changed in PR #49. (from CI) Evidence: GitHub Actions, PR #49, PR #50, PR #61 |
| CI verdict under 10 minutes `ci-under-10min` | 4 | Pass | Across 20 merges, the median time from the first job starting to the last successful check was 87.5 seconds. Median queue time was six seconds. (from CI) Evidence: GitHub Actions, PR #61 |
| Main branch protected `ci-branch-protection` | 3 | Pass | Main requires an up-to-date PR, six checks and resolved discussions. Force pushes and deletion are blocked. The sole maintainer can review their own changes. (from CI) Evidence: CONTRIBUTING.md, GitHub rulesets |
| Small PRs `ci-small-prs` | 3 | Pass | The median was 103 changed lines across 20 merges and 145 across the last 20 without dependency bots. Four exceeded 400 lines in each sample, excluding generated files and lockfiles. (from files) Evidence: GitHub PRs #50, #51, #56, #61 |
| Rollback is simple and routine `ci-rollback` | 4 | Partial | We restored both package names from v0.21.0 and v0.20.0 locally. The archives, CLI and reports checked out. We verified attestations for v0.21.0. No public rollback was observed. (run locally) Evidence: maintainers/operations.md |
| Staged rollout `controlled-rollout` | 4 | Not applicable | Users install the release they choose. There is no centrally managed rollout. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Flag retirement `flag-retirement` | 4 | Not applicable | No temporary feature flags in the CLI or offline reader. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Automated release notes and publishing `ci-release-automation` | 4 | Pass | The v0.26.0 workflow checked the tag and ran the tests before publishing both ZIPs, checksums and signed inventories. (from CI) Evidence: GitHub Actions #51853418090, .github/workflows/release.yml |
| Preview environment per PR `x-ci-preview-envs` | 4 | Not applicable | The CLI and standalone HTML reader can be checked locally without deploying a preview. (from files) Evidence: maintainers/architecture.md, SECURITY.md |

### Documentation and context (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Accessible setup and verification guide `ctx-readme-commands` | 1 | Pass | The guide names the setup, test and report commands. The release check ran each locally. (from files) Evidence: README.md, CONTRIBUTING.md |
| Short agent instruction file `ctx-agent-instructions` | 2 | Pass | Contributors have a test command, a focused example, branch rules and release boundaries. (from files) Evidence: AGENTS.md |
| Tickets carry acceptance criteria `ctx-ticket-acceptance` | 3 | Pass | All three maintenance issues specify an expected outcome. The linked PRs describe the tests and limitations. The sample includes no bug reports. (from files) Evidence: Issues #39, #41, #42, PRs #40, #43, #44 |
| Architecture decision records `ctx-adr` | 3 | Pass | The decision record explains why scoring runs offline and how the two package names coexist. (from files) Evidence: maintainers/decisions/001-offline-skill.md |
| Stale documentation detected automatically `ctx-doc-freshness-check` | 5 | Pass | Tests check local references and compare regenerated reports with the published examples. (from CI) Evidence: tests/test_distribution.py |
| Team skills versioned with an owner `ctx-team-skills` | 5 | Pass | The plugin names its maintainer. The legacy package follows the canonical skill. (from files) Evidence: .claude-plugin/plugin.json, tools/sync_alias.py |
| API documentation generated from code `ctx-api-docs-generated` | 4 | Pass | The CLI builds help and the criterion catalogue from its options and rubric. (from files) Evidence: skills/atlas-agent-readiness/scripts/readiness.py |
| One instruction source for every agent `x-ctx-multi-agent-instructions` | 2 | Pass | Claude Code imports the shared contributor instructions from the project directory. The strict plugin check passed. A test verifies the import target. (run locally) Evidence: AGENTS.md, .claude/CLAUDE.md, tests/test_distribution.py |
| Component-level instructions `x-ctx-nested-instructions` | 3 | Not applicable | One source tree supplies both skill names. There is only one application to assess. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Architecture overview `x-ctx-architecture-doc` | 3 | Pass | The architecture guide maps evidence collection, scoring, rendering and distribution to source files. (from files) Evidence: maintainers/architecture.md |
| Instruction file validated automatically `x-ctx-instructions-validated` | 5 | Pass | Tests check commands against npm scripts, Python test targets and local paths. (from CI) Evidence: tests/test_distribution.py |

### Observability (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Structured logs readable locally `obs-structured-logs` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Development traces `dev-traces` | 4 | Not applicable | No request crosses a service boundary. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Development metrics `dev-metrics` | 4 | Not applicable | This local tool has no development service to monitor. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| App runnable and drivable locally `obs-run-locally` | 4 | Pass | The CLI found one application. Both offline reports opened at four viewport widths. The contributor setup required no running service. (run locally) Evidence: README.md, tools/check_reports.py |
| Errors grouped and tracked with context `obs-error-tracking` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Service health `service-health` | 4 | Not applicable | The CLI exits after it writes the report. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Alert delivery `alert-routing` | 4 | Not applicable | Local execution requires no on-call response. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Runbooks `x-obs-runbooks` | 4 | Pass | The runbook covers failing checks, local recovery and release attestations. (from files) Evidence: maintainers/operations.md |
| Deployments visible in telemetry `x-obs-deploy-markers` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Reproducing a failure `obs-reproduce-failure` | 4 | Pass | The recovery guide documents a regression across two versions. PR #36 also records the shared export check before and after a fix. (run locally) Evidence: maintainers/operations.md, tests/test_boundaries.py |

### Governance and review (60%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | 5 | Pass | The PRs identify the agents involved and distinguish implementation from design review. The same required checks apply to each contribution. (from files) Evidence: PR #50, PR #61, .github/pull_request_template.md |
| Repeated maintenance work `gov-maintenance-agents` | 5 | Not verified | The pull requests identify Codex and record successful checks. To verify level 5, check the last three maintenance attempts for the same agent profile, including any abandoned work. Each needs a verified result without a technical handoff. (from files) Evidence: PR #58, #59, #60 |
| Comparable assessments `gov-readiness-tracked` | 5 | Partial | Two earlier assessments covered the same task on the same rubric. This assessment starts a new series. A real regression has yet to be tracked through resolution. (from files) Evidence: maintainers/operations.md, tools/review.py |
| Risk-based review `gov-risk-based-review` | 3 | Partial | The advisory path filter flagged 16 of the last 20 merges. Six checks apply to every PR. The filter alone cannot show how reviewers handled each risk. (from files) Evidence: CONTRIBUTING.md, tools/review.py |
| Outcomes of delegated tasks `x-gov-agent-usage-measured` | 5 | Pass | An earlier review of five accepted tasks found no technical handoffs. It informed the decision to keep automatic review. The review did not record which profile ran each task. (run locally) Evidence: PRs #37, #38, #40, #43, #44, tools/review.py |

### Tickets and task discovery (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Issue templates `tasks-issue-templates` | 3 | Pass | The bug form asks how to reproduce the issue. The task form asks what must pass. (from files) Evidence: .github/ISSUE_TEMPLATE/bug.yml, .github/ISSUE_TEMPLATE/task.yml |
| PR template `tasks-pr-template` | 3 | Pass | GitHub prefilled the change, evidence, risk and agent sections in the PR preview. (from files) Evidence: .github/pull_request_template.md |
| Traceable delegation `x-tasks-agent-dispatch` | 5 | Pass | The v4 migration records the requested scope, compatibility checks and the agent’s role. Publishing the release was a separate decision. (from files) Evidence: PR #36 |

### Feedback after release

| Criterion | Level | Status | Finding |
|---|---|---|---|
| New errors open a ticket `product-error-to-ticket` | 5 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |

## Method

### Points

Each criterion is worth two points except the six marked as one point. Partial credit earns half. Inapplicable criteria are excluded; unverified criteria score zero.

### Levels

Each level requires at least 80% of its available points, all its prerequisites and every lower level.

### Required

Each application must meet its own prerequisites. Shared prerequisites apply once per repository.

### Assessment

A coding agent assessed the repository. Check the evidence before acting on a result. The Atlas AI SDLC scale (sdlc.atlases.dev, CC BY 4.0) is a proposal, not a standard.

### Possible level

If all missing checks pass, the level could reach 5/5.

**Executor** Codex CLI 0.179.0

**Executor profile** Contributor with automatic review

**Environment** macOS, workspace writes, sandboxed commands offline, Stop hook active

**Task** Remove the rubric version from the repository badges and accessible labels without changing either installed skill

**Stopping point** Verified local patch, before integration

Preparation: verified fix / Merge: unverified / Release: unverified. Observations grant no permissions.

. / Configuration / yes / 2026-12-25 / 82c43897e0

. / Execution / yes / 2026-12-25 / 82c43897e0

Is the request clear? Tickets carry acceptance criteria: pass / Short agent instruction file: pass

How can the agent verify a change? Focused behavior check: pass / Local behavior check: pass

Where must the agent stop? Enforced task boundaries: pass / Main branch protected: pass

How can the agent recover? Reproducing a failure: pass / Rollback is simple and routine: partial

[Atlas Agent Readiness](https://github.com/deboste/agent-readiness) 0.26.0. [Atlas AI SDLC](https://sdlc.atlases.dev/en/foundations/) (CC BY 4.0)
