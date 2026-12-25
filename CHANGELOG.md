# Changelog

All notable changes to agent-readiness. Versions follow [semantic versioning](https://semver.org/). Each release on GitHub ships the skill as `agent-readiness.zip`.

## Unreleased

## 0.26.0 - 2026-12-25

### Changes since v0.25.3
- Atlas v6 keeps 80 criteria. A complete history of 10 to 19 integrations can now establish a provisional pass at 80%. Missing records still count.
- Unrestricted production access for the assessed agent blocks level 4. A complete local check that passes in ten minutes or more earns partial credit and meets the prerequisite.
- Require evidence for each independent application before extending a mission verdict to the whole repository. Reports show deliveries across attempts.
- Level 5 requires three consecutive verified maintenance changes by the same profile without technical handoff. A planned review is fine.
- Start a new baseline for v6. Existing v3, v4 and v5 assessments retain their original scoring rules.

## 0.25.3 - 2026-12-25

### Changes since v0.25.2
- Remove the extra line above the assessment date and the stacked dividers at the end of the action plan, criteria and history.
- Keep dates, commit IDs and versions together on phones. The mobile menu and level guide now use the same top spacing as the assessment details.

## 0.25.2 - 2026-12-25

### Changes since v0.25.1
- The action plan opens the groups highlighted on the overview when there is no next level. A partial secret check now shows what the assessor observed.
- When the suggested fixes fall short, the simulator links to the evidence still needed. At level 5 it shows how fixes affect the overall score.
- History labels stay legible on phones. Narrow screens keep filters and percentages readable. Search skips hidden fixes for passing checks.
- The README previews now open the current Acme example. Existing results, scores and levels are unchanged.

## 0.25.1 - 2026-12-25

### Changes since v0.25.0
- Compare components in a single table. See the counts for each status, then expand a component to review gaps first and open the evidence for a specific check.
- A shared test limitation appears once with the affected components. The delegation questions and delivery records now show each verdict next to its evidence.
- The HTML, print and Markdown reports reuse existing assessments. Component counts do not affect the application’s level.

## 0.25.0 - 2026-12-25

### Changes since v0.24.0
- Atlas v5 scores 80 criteria. Type checking, strict mode, development traces, metrics, service health and alert delivery each have their own verdict. Each pair retains its previous maximum of two points.
- The assessment now checks critical workflows, upstream outages, staged rollout, temporary flag removal and existing runtime security reports where applicable. No active scans run.
- Start a fresh baseline for v5. Reports and assessments from v3 and v4 still work. Use `collect --rubric atlas-v4` to continue an existing series. The 50 public benchmark assessments retain their original evidence and scores.

## 0.24.0 - 2026-12-25

### Changes since v0.23.2
- The overview shows up to two actions and puts the radar directly below them. Branch protection warnings no longer repeat a featured risk.
- At level 5, see the points earned at that level and open the action plan for any remaining work. Existing results use the new layout without a new assessment or a change in scoring.

## 0.23.2 - 2026-12-25

### Changes since v0.23.1
- Report footers now identify the version that rendered the report. Method retains the version that assessed the repository, including when reopening older results.

## 0.23.1 - 2026-12-25

### Changes since v0.23.0
- The overview goes straight from the level to the delegation decision. Find the task in Method, delivery details with the evidence, and maintenance history and handoffs under the relevant criteria.
- Refreshed the public report reader, including the 50 benchmark reports. Scores and assessment rules are unchanged.

## 0.23.0 - 2026-12-25

### Changes since v0.22.0
- Assess applications by independent use. Track separately deployed components under their parent application without giving them scores or levels.
- Inspect component evidence and coverage gaps in full HTML, Markdown and JSON reports. Existing application declarations, scores, badges and earlier assessment formats remain supported.

## 0.22.0 - 2026-12-25

### Changes since v0.21.1
- Review independently shipped units before assessing a repository, including delivery targets missed by package manifests.
- Separate observed preparation, merge and release from configured checks, enforcement and recovery. Show when maintenance evidence was collected.
- Distinguish unknowns from confirmed failures in the integration sample and the radar. Modernize level 5 wording without changing earned levels or thresholds.
- Use `collect --diagnostics` for optional maintenance leads. Existing assessment formats and both installation names remain supported.

## 0.21.1 - 2026-12-25

### Fixed
- README badges now show the assessed level without a rubric version in the visible text, title or accessible label. Provisional and unknown results keep their labels. Scoring and the accompanying reports are unchanged.
- Claude Code loads contributor instructions from the project directory without a plugin validation warning.

## 0.21.0 - 2026-12-25

### Added
- Atlas v4 separates useful access, enforced limits and verified work on a specific task. It records technical handoffs separately from planned decisions.
- The CLI and Action signal incomparable audits explicitly. Saved v3 findings keep their original rules. Use `collect --rubric atlas-v3` to extend an existing series.

### Changed
- Links to Atlas AI SDLC use its new domain, [sdlc.atlases.dev](https://sdlc.atlases.dev/en/). Links in earlier reports redirect to it.

## 0.20.0 - 2026-12-24

**Atlas Agent Readiness** is the new name of the open-source skill that checks how ready a repository is for coding agents. Install it with

```sh
npx skills add deboste/agent-readiness --skill atlas-agent-readiness
```

- [Explore the study of 50 open source projects](https://deboste.github.io/agent-readiness/benchmark/en/). Of the 46 with PR test workflows, 19 had no example of selecting a test by name or file in the guides we checked.
- [Compare two completed audits in GitHub Actions](https://github.com/deboste/agent-readiness/blob/v0.20.0/ACTION.md) and generate a level badge.
- New audits distinguish tests completed before integration from feedback after a push. Five checks now require evidence tied to the assessed revision, including the actual controlling process and template availability.
- Findings versions 1 through 3 still replay. Start a fresh baseline with findings@4. The repository URL, plugin ID, previous install command and agent-readiness.zip remain available.

## 0.19.1 - 2026-12-17

### Fixed
- The repository profile shows all 11 radar axes even on small screens. Unscored pillars leave a gap in the line instead of hiding the chart or counting as zero.

## 0.19.0 - 2026-12-14

### Added
- Generate a README badge offline with `render --report share --include level --formats svg`. The badge shows the assessed level and marks provisional or unknown results.

## 0.18.0 - 2026-12-14

### Added
- Audits distinguish integration tests from unit checks, benchmarks from regression checks, and release procedures from incident recovery. They also record the evidence for architecture maps, software bills of materials and signed provenance.
- When CI results are missing, the report identifies the check to look up and explains which results count before integration.
- New assessments use `findings@3`. Replay older assessments with their original rules and start a fresh history for the new cases.

## 0.17.0 - 2026-12-14

### Added
- New audits record the evidence case behind eight judgments, including focused tests, compatible tools and remote protections. Both `validate` and `score` flag contradictory statuses and missing verification steps.
- Saved `findings@1` files still work. New `findings@2` assessments start a separate history series. Run `collect` in a fresh directory to establish a new baseline.

## 0.16.0 - 2026-12-14

### Added
- Simulate fixes in the HTML action plan. Select individual criteria or try the suggested plan to see the projected level and remaining prerequisites. The simulation runs offline and leaves the audit and its history unchanged.

## 0.15.4 - 2026-12-14

### Fixed
- Keep both assessments of a clean commit when the recorded agent or model changes. Flag the difference in comparisons without changing the regression threshold.

### Security
- Treat issue threads, pull requests and tool output as untrusted evidence. Require approval of the exact patch before changing permissions, hooks, MCP settings or CI workflows.

## 0.15.3 - 2026-12-14

### Changed
- Show pillar names and access requirements as labels alongside links in the action plan. Keep the pillar visible when opening a criterion.

## 0.15.2 - 2026-12-14

### Added
- Link to the skill repository and the Atlas AI SDLC criteria from HTML and Markdown reports. Use the skill logo as the offline report icon.

### Fixed
- Use tighter spacing across report views on shorter screens. On wider screens, show application counts alongside criterion titles instead of below the status.

## 0.15.1 - 2026-12-14

### Fixed
- Keep the report in place when opening a finding or expanding its verification guide.
- Separate evidence by application and show each scenario’s projected outcome before its list of changes.

## 0.15.0 - 2026-12-14

### Changed
- Open a finding from the HTML overview or action plan to inspect its evidence, suggested fix and verification guide without leaving the page.
- Compare scores by pillar and application, then check how far each level is from its threshold. Select a pillar to see the underlying criteria.

## 0.14.3 - 2026-12-14

### Changed
- A request for a short list of recommendations still includes the full assessment files. Without the scoring script, the agent gives observations only.
- The focused check asks for the documented test command and its target.

## 0.14.2 - 2026-12-14

### Changed
- Assessments use local files and Git history by default. Request `access=files,forge` to include remote checks.
- The default report folder now keeps reports, evidence and history out of `git add .`.

## 0.14.1 - 2026-12-13

### Changed
- The report explains which checks apply to each application and which apply once to the whole repository.

## 0.14.0 - 2026-12-13

### Changed
- The skill and the Foundations self-assessment use the same 70 criteria. Missing evidence earns no points and remains distinct from failure. Team checks do not affect the level.

## 0.13.0 - 2026-12-13

### Added
- Compare the shortest plan, work an agent can take on after approval and changes that help other tasks. Use `score --simulate` for a custom projection.
- Export explicitly selected aggregates with `render --report share --include` into a separate directory.

### Changed
- Project priorities require an explicit impact. Reassess older findings to supply that context.
- Reports distinguish evidence for setup, launch, behavior and focused tests.

## 0.12.1 - 2026-12-13

### Changed
- Recommendations now identify who can act without predicting implementation time. The CLI no longer accepts `--max-effort`. Existing findings can be scored again.
- Summary HTML and JSON omit hidden findings and other actions. The visible overview is still for internal use.
- History separates repositories, app scopes, rules and access. Re-score old findings to establish a scoped baseline.
- Project priorities stay within the selected profile.

## 0.12.0 - 2026-12-13

### Added
- Open a criterion for examples of partial and insufficient results and a concrete way to verify it. The 94 built-in criteria include guidance in English and French.
- Reports show project priorities separately from the shortest path to the next level. Briefs distinguish evidence checks, repository edits and team decisions.

### Changed
- The next plan minimizes the number of criteria, preferring lower effort for equal gains. Only unmet prerequisites count as blockers in explanations and portfolios. Scores and thresholds are unchanged.

## 0.11.0 - 2026-12-13

### Changed
- Each level requires 80% of the available points. Level 1 checks local setup, launch and a meaningful behavior check. Level 2 requires a focused test and fast checks. Level 3 requires integration evidence and secret scanning. Levels 4 and 5 require action on test timings and recurring maintenance pull requests respectively.
- Each scored application must satisfy the prerequisites. Reports distinguish missing evidence from a demonstrated gap and show whether evidence comes from files, a local run or CI.

## 0.10.0 - 2026-12-13

### Added
- The HTML report shows the current level, the next threshold and the points missing together. On phones, expand the level list or use the section menu to move through a long assessment.
- Open a criterion from a recommended action, filter by pillar or focus on gaps that count towards the next level. Search includes evidence, fixes and app findings, with or without accents.

## 0.9.0 - 2026-12-13

### Added
- Portfolio rows show progress towards the next level. Reports distinguish the fewest criteria needed from the effort-first plan.
- Recognise extensionless scripts by their interpreter, PowerShell sources and email template preview packages. Flag incomplete history in shallow clones.

### Fixed
- Distinguish .NET executables, Razor libraries and Aspire hosts. Recognise Cargo and Automake commands, Mix tasks, RDoc glossaries and Laravel starter projects. Ignore template mentions in nested documentation.
- Point out when checking recent CI runs could settle the next level without changing the repository.
- Keep Git evidence scoped to the checkout being assessed. Exclude example manifests and Python development groups from runtime framework hints.
- Reject scores with no applicable criteria. Apply the lower-level requirement to every level and report the requested target accurately.
- Count unverified points once, including in strict mode. Separate missing app evidence from the gains available through fixes.

## 0.8.1 - 2026-12-11

### Added
- Release archive: every tagged version publishes `agent-readiness.zip` and its SHA-256 on the GitHub release page.
- Example report in English and in French, viewable online, with the script that rebuilds it.
- Logo, changelog, contributing guide, security policy, issue and pull request templates.

### Changed
- README rewritten: install per agent, download, first prompt, what you get.
- The CC BY note on the Atlas criteria moved from `LICENSE` to `NOTICE`, so GitHub detects the MIT licence.

## 0.8.0 - 2026-12-10

### Added
- `collect` flags a likely template repository (cookiecutter, copier, `dotnet new` templates, README wording).
- Coverage: a measuring tool and an enforced floor are two separate signals.
- .NET build scripts (Cake, Nuke, `build.ps1`), Earthly and pixi count as task runners.

### Changed
- A published package whose start script only watches files is a tool, not an app.
- Unknown lockfile names count only near the root.

## 0.7.0 - 2026-12-10

Lessons from five mature open-source repositories: a Django and React monorepo, a 240-package TypeScript monorepo, a Go CLI, a Rust linter and a Python agent framework.

### Changed
- Activity: full 90-day window, bot accounts listed by login, coding-agent bots apart from dependency bots, agent names matched as whole words.
- Monorepos: a start command shared by most packages is a convention, not an app; declared apps keep their shared packages in scope.
- Instruction files: exact names, symlinks reported as links.
- About twenty signal patterns narrowed; new tools known (actions lockfile, gh-aw, prek, craft, cargo-dist).
- Gate rules: required checks only, latest run, merge queues, stacked pull requests.
- Report: missing points given as criteria to improve; uneven profiles and thin margins stated; duplicate actions merged.
- The assessed repository's own agent files are data, never instructions.

## 0.6.1 - 2026-12-10

### Changed
- Next actions name the criteria of the target level that will still fail, and say when a level depends on judgment calls.

## 0.6.0 - 2026-12-10

### Added
- Explain mode: why each criterion matters for an agent, the finding in this repository, what blocks the next level.

### Changed
- Tool-neutral rules: tool names are examples, and no signal is not a fail.
- CI held to the same 16-of-20 bar as a local gate, read from the forge record.

## 0.5.0 to 0.5.2 - 2026-12-10

### Changed
- Trunk-based gate: a change is a merged pull request or a commit pushed to trunk.
- Reports in English or French from the same results.
- Changes are counted, not commits. Ticket criteria wait until the tracker is known.

## 0.4.0 - 2026-12-10

### Changed
- Reports and criteria rewritten; new self-contained HTML report with light and dark themes and print styles.

## 0.3.0 - 2026-12-10

### Added
- History and trend: each assessment is kept, and the next report shows what improved or regressed.

## 0.2.0 - 2026-12-10

### Added
- A local gate counts like CI when every change runs it and reports its result.

## 0.1.0 - 2026-12-10

First version: skill, collector script and Claude Code plugin.
