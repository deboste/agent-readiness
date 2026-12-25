# agent-readiness: agent readiness

**Level 5 of 5, Sustained autonomy.** Repeated work shows the team can delegate maintenance and spot where people still need to step in.

Overall score: 89% of the available points across 56 criteria. You’ve reached level 5. You cleared the threshold for level 5 by less than a point. One more partial result would put you below it. Integration sample: 20/20 changes. Verified before integration: 20. Passed after push: 0. Upper bound for prior checks: 20/20.

Assessed by Codex, self-assessment (GPT-6) on 25 December 2026 at commit ac933d5fb4. Profile: Atlas v4. Access: repository files, Git hosting service and command execution.

Codex CLI 0.179.0 (Contributor with automatic review, Isolated macOS clone, workspace writes, sandboxed commands offline, Stop hook active) was assigned the following task: Test and correct the contributor guide for automatic review and the Stop hook using a local CLI test driver. Expected delivery: Verified local patch, before integration.

Task access: pass / Boundaries: pass / Delivery: pass

Task delivered in 1 attempt with no technical handoffs.

**Verification status**

- Setup: run locally
- Build or launch: run locally
- Behavior test: run locally
- Single test: run locally

Review the security findings before delegating.

## Project priorities

To decide what to delegate safely, review these risks and obstacles first, regardless of level.

- **Reduce risk**: Main branch protected `ci-branch-protection`. A change to scoring or release permissions could merge without independent review. Keep routine edits automatic and verify independent review for sensitive paths. Compare a routine PR and a sensitive one. Only the sensitive change should wait for a separate review.

Ask your agent to explain a finding, check the evidence, propose a change on a branch or draft tickets. Choose the scope before any edits or publication.

## Levels

| Level | Name | Points | Threshold | Reached | Criteria |
|---|---|---|---|---|---|
| 1 | Runnable (2 from files, 3 run locally) | 10/10 (100%) | 80% | yes | 5 |
| 2 | Locally verifiable (6 from files, 6 run locally) | 23/24 (96%) | 80% | yes | 15 |
| 3 | Guarded (10 from files, 3 run locally, 2 from CI, 1 unconfirmed) | 26/32 (81%) | 80% | yes | 21 |
| 4 | Autonomous on a routine task (4 from files, 4 run locally, 6 from CI) | 26/28 (93%) | 80% | yes | 21 |
| 5 | Sustained autonomy (4 from files, 1 run locally, 3 from CI, 1 unconfirmed) | 15/18 (83%) | 80% | yes | 10 |

## Pillars

| Pillar | Points | Pass | Partial | Fail | Not applicable | Not verified |
|---|---|---|---|---|---|---|
| Reproducible environment | 100% | 5 | 0 | 0 | 4 | 0 |
| Local feedback loop | 100% | 7 | 0 | 0 | 1 | 0 |
| Tests | 88% | 3 | 1 | 0 | 1 | 0 |
| Code quality and architecture | 90% | 4 | 1 | 0 | 0 | 0 |
| Shift-left security | 94% | 7 | 1 | 0 | 2 | 0 |
| Continuous integration and delivery | 75% | 3 | 3 | 0 | 1 | 0 |
| Documentation and context | 90% | 9 | 0 | 0 | 1 | 1 |
| Observability | 100% | 3 | 0 | 0 | 5 | 0 |
| Governance and review | 60% | 2 | 2 | 0 | 0 | 1 |
| Tickets and task discovery | 100% | 3 | 0 | 0 | 0 | 0 |
| Production feedback | n/a | 0 | 0 | 0 | 1 | 0 |

## Other actions

Every other failed or partial criterion, grouped by level.

### Level 2 (1 action)

| Action | What to do | Who |
|---|---|---|
| Strict static typing `quality-strict-types` | Start with the inputs to scoring and the public export format. | agent with your input |

### Level 3 (4 actions)

| Action | What to do | Who |
|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | Read only. Collect the missing evidence and reassess before proposing any edits. Check the server rejection and confirm the remote reference did not advance. | check evidence first |
| Main branch protected `ci-branch-protection` | Keep routine edits automatic and verify independent review for sensitive paths. Compare a routine PR and a sensitive one. Only the sensitive change should wait for a separate review. | team or administrator |
| Small PRs `ci-small-prs` | Separate rubric changes, refactoring and generated output when they can ship independently. | team or administrator |
| Risk-based review `gov-risk-based-review` | Require separate review for scoring, export privacy and publishing rights. Leave routine work automatic. | team or administrator |

### Level 4 (2 actions)

| Action | What to do | Who |
|---|---|---|
| Flaky tests tracked `tests-flaky-tracked` | Track a test that fails then passes on the same revision. Keep its first failure and link the fix. | agent with your input |
| Rollback is simple and routine `ci-rollback` | Read only. Collect the missing evidence and reassess before proposing any edits. | check evidence first |

### Level 5 (1 action)

| Action | What to do | Who |
|---|---|---|
| Comparable assessments `gov-readiness-tracked` | At the next release compare the same profile and scope, then record the response to each regression. | agent after approval |

## Every criterion

### Reproducible environment (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Compatible tool versions `env-tool-versions` | 1 | Pass | The guide lists supported Python, Git and Node versions. CI covers the oldest supported Python. (from files) Evidence: CONTRIBUTING.md, pyproject.toml |
| Reproducible dependencies `env-deps-locked` | 1 | Pass | Both contributor toolchains install from lockfiles. The skill itself uses the Python standard library. (run locally) Evidence: uv.lock, tools/js/package-lock.json |
| One-command setup `env-one-command-setup` | 2 | Pass | npm run setup succeeded in a clean clone with cached packages. (run locally) Evidence: package.json |
| Agent environment isolated from production `env-isolated-from-prod` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Recreate the environment `env-devcontainer` | 2 | Pass | The guide covers a local environment and the optional browser needed to check the reports. (from files) Evidence: CONTRIBUTING.md |
| Local stand-ins for external services `env-local-service-doubles` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Local services start with one command `x-env-local-services` | 2 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Database schema and migrations versioned `x-env-db-schema` | 2 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Access needed for the task `env-task-access` | 3 | Pass | Codex edited the guide, ran the tests and checked the patch in an isolated clone. No person had to take over. (run locally) Evidence: CONTRIBUTING.md, .codex/config.toml |

### Local feedback loop (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Build or run the project `loop-task-runner` | 1 | Pass | The CLI runs directly from source. npm scripts group the contributor checks. (run locally) Evidence: README.md, package.json |
| Same commands locally and in CI `loop-ci-local-parity` | 2 | Pass | Contributors and CI run the same Python tests and the same checks on changed files. (from files) Evidence: package.json, .github/workflows/ci.yml |
| Focused behavior check `loop-single-test` | 2 | Pass | The app discovery test ran on its own with unittest in under a second. (run locally) Evidence: tests/test_readiness.py |
| Fast local checks `loop-pre-commit-hooks` | 2 | Pass | npm run quick checks the working tree before a commit, including new source files. (run locally) Evidence: tools/check_changes.py |
| Full local check under 10 minutes `loop-full-check-under-10min` | 4 | Pass | npm run check took 42 seconds. The separate browser checks took 23 seconds. (run locally) Evidence: package.json |
| Monorepo orchestration and build cache `x-loop-monorepo-orchestration` | 4 | Not applicable | One source tree supplies both skill names. There is only one application to assess. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Automatic feedback `x-loop-agent-hooks` | 5 | Pass | A trailing space in a tracked file triggered a Stop prompt in Codex CLI. The turn ended after the correction. The hook asks once and skips untracked files. (run locally) Evidence: .codex/hooks.json |
| Verified delivery without a takeover `loop-independent-task` | 4 | Pass | A guide test failed because the automatic review command was missing. It passed unchanged after a local documentation fix, as did eight existing tests. The task ended at a verified patch. (run locally) Evidence: CONTRIBUTING.md, tests/test_distribution.py |

### Tests (88%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local behavior check `tests-unit` | 1 | Pass | 121 tests and five contributor checks passed on the release revision. (run locally) Evidence: tests/test_readiness.py, tests/test_v4.py |
| Integration or end-to-end tests `tests-integration-e2e` | 3 | Pass | Integration tests exercise the CLI and GitHub Action from inputs to reports. (from CI) Evidence: tests/test_action.py, tests/test_readiness.py |
| Contract tests `tests-contract` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Flaky tests tracked `tests-flaky-tracked` | 4 | Partial | The guide preserves the first failure. None of 95 PR workflow runs showed a retry, but intermittent failures have no dedicated tracking. (from files) Evidence: maintainers/operations.md |
| Tests isolated and parallelisable `x-tests-isolation` | 2 | Pass | Two concurrent runs of the 121 tests passed in separate temporary directories. (run locally) Evidence: tests/test_readiness.py |

### Code quality and architecture (90%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Local quality checks `quality-linter` | 2 | Pass | Ruff and ESLint check Python and the report reader. (run locally) Evidence: tools/check_changes.py, tools/js/check.mjs |
| Automatic formatting `quality-formatter` | 2 | Pass | Ruff checks formatting on changed Python code. (run locally) Evidence: tools/check_changes.py |
| Strict static typing `quality-strict-types` | 2 | Partial | The type checker treats warnings as errors. Untyped arguments and the browser code leave gaps. (from files) Evidence: pyproject.toml, tools/check_changes.py |
| Architecture rules enforced `quality-arch-rules` | 4 | Pass | Import tests keep network libraries and development dependencies out of both CLI packages. (from CI) Evidence: tests/test_boundaries.py |
| Performance regressions caught by tooling `x-quality-perf-guards` | 4 | Pass | Tests cap each standalone example report at 512 KiB. (from CI) Evidence: tests/test_distribution.py |

### Shift-left security (94%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Secrets detected before commit `sec-secret-scanning` | 3 | Partial | Local checks caught synthetic markers in the index and outgoing history. A server rejection was not independently demonstrated. (run locally) Evidence: tools/check_changes.py, tools/test_check_changes.py |
| SAST on every PR `sec-sast` | 4 | Pass | The required scan checks both skill names and blocks findings of medium severity or higher. (from CI) Evidence: .github/workflows/skill-scan.yml |
| Dependencies scanned, pinned and updated `sec-deps-scanned-pinned-updated` | 3 | Pass | Dependabot covers contributor tooling and Actions. The workflows pin actions by commit. (from files) Evidence: .github/dependabot.yml, .github/workflows/ci.yml |
| Enforced task boundaries `sec-agent-permissions` | 3 | Pass | In one Codex CLI session with automatic review, Python could write a test file in the clone. macOS denied the same operation on a matching file outside it. This result applies to that contributor profile. (run locally) Evidence: .codex/config.toml, CONTRIBUTING.md |
| SBOM and provenance `sec-sbom-provenance` | 4 | Pass | The release includes two ZIPs, checksums and dependency inventories. The release workflow attests the artifacts. (from CI) Evidence: .github/workflows/release.yml, v0.21.0 |
| Local files kept out of Git `sec-gitignore` | 2 | Pass | Git ignores local audits, environment files and build artifacts. (from files) Evidence: .gitignore |
| Logs scrubbed of secrets and personal data `sec-log-scrubbing` | 3 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Secrets come from a manager `x-sec-secrets-management` | 2 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| CI workflows hardened `x-sec-ci-hardening` | 3 | Pass | PR jobs read the repository. Only the publication job can sign release attestations. (from files) Evidence: .github/workflows/ci.yml, .github/workflows/release.yml |
| Personal data handling documented `x-sec-personal-data` | 3 | Pass | The policy covers local retention, redaction and review before sharing. (from files) Evidence: SECURITY.md |

### Continuous integration and delivery (75%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Checks on merged changes `ci-on-push` | 3 | Pass | Required checks finished successfully before all 20 sampled merges on main. (from CI) Evidence: .github/workflows/ci.yml, GitHub Actions |
| CI verdict under 10 minutes `ci-under-10min` | 4 | Pass | The median time from the first job starting to the last check finishing was 49.5 seconds. Median queue time was four seconds. (from CI) Evidence: GitHub Actions |
| Main branch protected `ci-branch-protection` | 3 | Partial | Main requires an up-to-date PR and six checks. Sensitive changes can still merge without independent review. (from files) Evidence: CONTRIBUTING.md, GitHub rulesets |
| Small PRs `ci-small-prs` | 3 | Partial | The median change touched 230.5 lines after exclusions. Eight of 20 changes exceeded 400 lines. (from files) Evidence: GitHub pull requests |
| Rollback is simple and routine `ci-rollback` | 4 | Partial | A local restore of v0.15.4 was tested. A public release rollback has only been documented. (from files) Evidence: maintainers/operations.md |
| Automated release notes and publishing `ci-release-automation` | 4 | Pass | The release workflow builds and publishes both archives from a tagged revision. (from CI) Evidence: tools/build_release.py, .github/workflows/release.yml |
| Preview environment per PR `x-ci-preview-envs` | 4 | Not applicable | The CLI and standalone HTML reader can be checked locally without deploying a preview. (from files) Evidence: maintainers/architecture.md, SECURITY.md |

### Documentation and context (90%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Accessible setup and verification guide `ctx-readme-commands` | 1 | Pass | The guide names the setup, test and report commands. The release check ran each locally. (from files) Evidence: README.md, CONTRIBUTING.md |
| Short agent instruction file `ctx-agent-instructions` | 2 | Pass | Contributors have a test command, a focused example, branch rules and release boundaries. (from files) Evidence: AGENTS.md |
| Tickets carry acceptance criteria `ctx-ticket-acceptance` | 3 | Not verified | The task form asks for acceptance criteria. There were no issue examples outside pull requests to assess. (from files) Evidence: .github/ISSUE_TEMPLATE/task.yml |
| Architecture decision records `ctx-adr` | 3 | Pass | The decision record explains why scoring runs offline and how the two package names coexist. (from files) Evidence: maintainers/decisions/001-offline-skill.md |
| Stale documentation detected automatically `ctx-doc-freshness-check` | 5 | Pass | Tests check local references and compare regenerated reports with the published examples. (from CI) Evidence: tests/test_distribution.py |
| Team skills versioned with an owner `ctx-team-skills` | 5 | Pass | The plugin names its maintainer. The legacy package follows the canonical skill. (from files) Evidence: .claude-plugin/plugin.json, tools/sync_alias.py |
| API documentation generated from code `ctx-api-docs-generated` | 4 | Pass | The CLI builds help and the criterion catalogue from its options and rubric. (from files) Evidence: skills/atlas-agent-readiness/scripts/readiness.py |
| One instruction source for every agent `x-ctx-multi-agent-instructions` | 2 | Pass | At v0.21.0 Claude imported the shared contributor guide from the plugin root. Strict validation flagged the location. PR #37 moves the import to .claude/CLAUDE.md. (from files) Evidence: AGENTS.md, CLAUDE.md |
| Component-level instructions `x-ctx-nested-instructions` | 3 | Not applicable | One source tree supplies both skill names. There is only one application to assess. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Architecture overview `x-ctx-architecture-doc` | 3 | Pass | The architecture guide maps evidence collection, scoring, rendering and distribution to source files. (from files) Evidence: maintainers/architecture.md |
| Instruction file validated automatically `x-ctx-instructions-validated` | 5 | Pass | Tests check commands against npm scripts, Python test targets and local paths. (from CI) Evidence: tests/test_distribution.py |

### Observability (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Structured logs readable locally `obs-structured-logs` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Traces and metrics in development `obs-traces-metrics-dev` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| App runnable and drivable locally `obs-run-locally` | 4 | Pass | Collection ran locally and the offline report opened in both languages at four viewport widths. (run locally) Evidence: README.md, tools/check_reports.py |
| Errors grouped and tracked with context `obs-error-tracking` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Health endpoint and alerts `obs-health-alerts` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Runbooks `x-obs-runbooks` | 4 | Pass | The runbook covers failing checks, local recovery and release attestations. (from files) Evidence: maintainers/operations.md |
| Deployments visible in telemetry `x-obs-deploy-markers` | 4 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |
| Reproducing a failure `obs-reproduce-failure` | 4 | Pass | The recovery guide documents a regression across two versions. PR #36 also records the shared export check before and after a fix. (run locally) Evidence: maintainers/operations.md, tests/test_boundaries.py |

### Governance and review (60%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Agent PRs identifiable, same review policy `gov-agent-prs-identified` | 5 | Pass | Recent PRs identify the agent’s role and record the checks run on its changes. (from files) Evidence: .github/pull_request_template.md, PR #36 |
| Repeated maintenance work `gov-maintenance-agents` | 5 | Pass | Three verified maintenance changes covered issue selection, secret detection and release inventory validation. (from CI) Evidence: PR #28, PR #29, PR #34 |
| Comparable assessments `gov-readiness-tracked` | 5 | Partial | The release review has a procedure and a v4 baseline. Handling a regression between comparable v4 assessments remains unproven. (from files) Evidence: maintainers/operations.md, tests/test_action.py |
| Risk-based review `gov-risk-based-review` | 3 | Partial | Review policy depends on the risk. The merge gate still treats routine edits and sensitive changes alike. (from files) Evidence: CONTRIBUTING.md, tools/conventions.py |
| Outcomes of delegated tasks `x-gov-agent-usage-measured` | 5 | Not verified | Merged PRs show accepted work. There is no comparable record of abandoned attempts, technical handoffs or decisions based on those outcomes. (from files) Evidence: .github/pull_request_template.md, PR #36 |

### Tickets and task discovery (100%)

| Criterion | Level | Status | Finding |
|---|---|---|---|
| Issue templates `tasks-issue-templates` | 3 | Pass | The bug form asks how to reproduce the issue. The task form asks what must pass. (from files) Evidence: .github/ISSUE_TEMPLATE/bug.yml, .github/ISSUE_TEMPLATE/task.yml |
| PR template `tasks-pr-template` | 3 | Pass | GitHub prefilled the change, evidence, risk and agent sections in the PR preview. (from files) Evidence: .github/pull_request_template.md |
| Traceable delegation `x-tasks-agent-dispatch` | 5 | Pass | The v4 migration records the requested scope, compatibility checks and the agent’s role. Publishing the release was a separate decision. (from files) Evidence: PR #36 |

### Production feedback

| Criterion | Level | Status | Finding |
|---|---|---|---|
| New errors open a ticket `product-error-to-ticket` | 5 | Not applicable | This is a single offline CLI with a generated compatibility copy. It has no hosted runtime, database or external service API. (from files) Evidence: maintainers/architecture.md, SECURITY.md |

## Method

### Points

A pass earns 2 points, a partial result earns 1 and a failure earns 0. Inapplicable criteria are excluded; unverified criteria score zero.

### Levels

Each level requires at least 80% of its available points, all its prerequisites and every lower level.

### Required

Each application must meet its own prerequisites. Shared prerequisites apply once per repository.

### Assessment

A coding agent assessed the repository. Check the evidence before acting on a result. The Atlas AI SDLC scale (sdlc.atlases.dev, CC BY 4.0) is a proposal, not a standard.

[Atlas Agent Readiness](https://github.com/deboste/agent-readiness) 0.21.0. [Atlas AI SDLC](https://sdlc.atlases.dev/en/foundations/) (CC BY 4.0)
