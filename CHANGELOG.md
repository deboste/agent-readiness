# Changelog

All notable changes to agent-readiness. Versions follow [semantic versioning](https://semver.org/). Each release on GitHub ships the skill as `agent-readiness.zip`.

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
