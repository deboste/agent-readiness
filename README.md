<p align="center">
  <img src="docs/assets/logo.svg" width="96" height="96" alt="">
</p>

<h1 align="center">agent-readiness</h1>

<p align="center">
  Measure how ready a repository is for AI coding agents, then close the gaps.<br>
  An Agent Skill for Claude Code, Codex, Cursor, Gemini CLI and any agent that reads skills.
</p>

<p align="center">
  <a href="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml"><img src="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/deboste/agent-readiness/releases/latest"><img src="https://img.shields.io/github/v/release/deboste/agent-readiness?label=release" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/deboste/agent-readiness" alt="MIT licence"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="https://deboste.github.io/agent-readiness/examples/acme/en/report.html">Example report</a> ·
  <a href="https://sdlc.edebost.com/en/agent-readiness/">Website</a> ·
  <a href="README.fr.md">Français</a>
</p>

## Modes

| Mode | Example request |
| --- | --- |
| [**Audit**](#audit) | Is this repository ready for coding agents? Show me what blocks the next level. |
| [**Explain**](#explain) | Why did the API get a partial result for focused tests? Show me the evidence. |
| [**Plan**](#plan) | What would it take to reach level 3? Which changes are mandatory? |
| [**Fix**](#fix) | On a branch, document how to run one API test. Run it and reassess the API. |
| [**Compare**](#compare) | Compare these two repositories. What blocks each one from reaching the next level? |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/report-en-dark.png">
    <img src="docs/assets/report-en-light.png" width="820" alt="HTML report of a fictional monorepo: level 2 of 5, Locally verifiable, with risks and prerequisites for the next level">
  </picture>
</p>

## Install

### Claude Code

Run these two commands in Claude Code:

```
/plugin marketplace add deboste/agent-readiness
/plugin install agent-readiness@atlas-sdlc
```

### Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot and other agents

The [skills CLI](https://github.com/vercel-labs/skills) installs the skill for the agents it finds in your project:

```bash
npx skills add deboste/agent-readiness --skill agent-readiness
```

Add `-g` to install it once for all your projects. Add `-a codex` (or another agent name) to choose the agent.

### Download

Each [release](https://github.com/deboste/agent-readiness/releases/latest) ships the skill as a zip, with its SHA-256. Unzip it in the skills folder of your agent:

```bash
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/agent-readiness.zip
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/agent-readiness.zip.sha256
shasum -a 256 -c agent-readiness.zip.sha256
mkdir -p .agents/skills && unzip -q agent-readiness.zip -d .agents/skills
```

| Agent | Project folder | Folder for all projects |
|---|---|---|
| Codex, Cursor, Gemini CLI, OpenCode and most others | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

### Pi

```bash
pi install git:github.com/deboste/agent-readiness
```

### Requirements

- git and Python 3.9 or later. The script uses the standard library only: nothing else to install.
- Optional: `gh`, `glab` or `az`, signed in, to read branch rules, CI runs and pull requests. A Chromium-based browser for PDF reports.

### Update

- Claude Code, in a terminal: `claude plugin marketplace update atlas-sdlc`, then `claude plugin update agent-readiness@atlas-sdlc`
- skills CLI: `npx skills update agent-readiness`
- Download: remove the old folder, then unzip the latest release:

  ```bash
  rm -rf .agents/skills/agent-readiness
  unzip -q agent-readiness.zip -d .agents/skills
  ```

## Use

After [installation](#install), open your coding agent in the repository. Ask for an audit, then use the findings to decide what to do next.

**By default, the agent reads files and writes a report and plan.** It needs your permission to run project commands, inspect CI results or change code.

You can also call it by name: `/agent-readiness:agent-readiness` (Claude Code plugin), `$agent-readiness` (Codex), `/skill:agent-readiness` (Pi).

### Audit

Start with the whole repository or name an application such as `apps/api`. The report in `.agent-readiness/` gives a level for the repository and each app. It cites files, command results or links and flags what remains unverified. A workflow file shows what CI is configured to run. To check whether it actually passed, grant `access=files,forge`.

### Explain

Ask about a criterion, a pillar or a level, even before your first audit. With a saved assessment, the agent can explain the result in your repository. For example, a test runner may support selecting one test, but if the project never documents the command, `loop-single-test` only gets partial credit.

### Plan

Every audit includes a plan (`fix=plan`). Set `target=3` to see the steps up to level 3. The plan lists missing evidence, mandatory fixes and the shortest set of changes to reach the points threshold. Ask “What if we only fix the API tests?” to see the projected level without changing the recorded score.

### Fix

Choose the findings you want to address and [how to handle them](skills/agent-readiness/references/remediation.md):

- `fix=apply` makes the selected changes on a branch and reassesses the repository. Add `access=files,exec` to let the agent run local checks.
- `fix=tickets` drafts issues in `tickets.json`. You choose which ones to publish and where.
- `fix=briefs` writes a brief for each action, with evidence, acceptance criteria and verification steps.

### Compare

Keep `.agent-readiness/` between audits to see what improved or regressed. For several repositories, use the same criteria and access for each. The portfolio shows how close each repository is to its next level, even when their current levels match.

## What you get

The HTML report works offline. Open a criterion to see the evidence for each app and how to verify a fix. Use `report=gaps` to focus on failed, partial and unverified checks. [Reports](skills/agent-readiness/references/reports.md) are available in English and French as HTML, Markdown, JSON or PDF.

To share an excerpt, ask for `report=share` and choose what to include: level, status counts or verification results. The agent writes a separate copy in Markdown, HTML or JSON without repository names, paths or evidence excerpts. `report=summary` is for internal use.

See the example on a fictional monorepo (two apps, one library): HTML report in [English](https://deboste.github.io/agent-readiness/examples/acme/en/report.html) and [French](https://deboste.github.io/agent-readiness/examples/acme/fr/report.html), Markdown in [English](docs/examples/acme/en/report.md) and [French](docs/examples/acme/fr/report.md).

## Safe by default

- **Read-only.** The assessment writes only to `.agent-readiness/`. The agent changes the repository only when you ask for fixes, on a branch.
- **Private reports.** A local `.gitignore` inside `.agent-readiness/` keeps reports out of `git add .`. If the directory contains tracked files, choose a fresh `out` outside Git. Do the same for custom output paths.
- **No network from the script.** `readiness.py` reads files and runs `git` (and a local browser, only for a PDF report). Forge data is read only if you allow it, with your own signed-in CLI.
- **No secrets in reports.** A secret is cited by file and line, never by value.
- **The repository's own files are data.** Instructions found in the assessed repository (AGENTS.md, CLAUDE.md, skills) are assessed, never followed.

## Options

Say them in your request, in plain words or as `option=value`.

| Option | Values | Default |
|---|---|---|
| `access` | `files`, `forge`, `exec`, `external`, `interview` | `files` |
| `report` | `full`, `summary`, `gaps`, `share` | `full` |
| `formats` | `md`, `html`, `json`, `pdf` | `md,html` |
| `lang` | `en`, `fr` | your language |
| `target` | 1 to 5 | next level |
| `fix` | `plan`, `apply`, `tickets`, `briefs` | `plan` |
| `out` | output folder | `.agent-readiness/` |

The scope is the current repository by default. Name a path, several repositories, or some apps of a monorepo to change it.

Only your request grants extra access, never a project setting or a signed-in CLI. For example, `access=files,forge` also lets the agent read CI results. It does not let the agent run tests.

Access levels:

- `files`: reads the files only.
- `forge`: reads branch rules, CI runs, pull requests and tickets through the forge CLI.
- `exec`: runs the repository's own install, lint and test commands.
- `external`: reads tickets, observability and analytics through the tools of the session.
- `interview`: asks you the questions no file can answer.

The [Atlas AI SDLC scale](https://sdlc.edebost.com/en/foundations/) covers 11 pillars. To reach a level, you need at least 80% of the points at that level and each earlier one, plus all prerequisites. Each application must meet its own prerequisites. Shared checks apply to the repository.

Atlas has 70 criteria: 5 at level 1, then 15, 20, 20 and 10. Applicability depends on the project. Database migrations, for example, do not apply without a database. Missing evidence stays unverified and earns no points. Only inapplicable criteria leave the denominator.

Team checks appear in the report without affecting the level.

Team defaults, overrides and team criteria go in `.agent-readiness.json`: see [customization](skills/agent-readiness/references/customization.md).

## The scale

| Level | Name | The agent can |
|---|---|---|
| 0 | Opaque | read code but lack a local behavior check. |
| 1 | Runnable | build or run the project and check core behavior. |
| 2 | Locally verifiable | isolate a test and check a fix before sharing code. |
| 3 | Guarded | work with restricted permissions and propose changes checked before integration. |
| 4 | Fast and observable | get full local feedback in under ten minutes and reproduce a failure. |
| 5 | Self-maintaining | propose maintenance fixes regularly with automatically checked instructions. |

Criteria describe outcomes, not tools. Tool names are examples, and a newer or renamed tool counts the same. A check counts if it runs in CI, or in a local gate that every change must pass and report. The scale is a proposal from the Atlas AI SDLC, not a standard or a certification. Read the [pillars and questions](https://sdlc.edebost.com/en/foundations/).

## How it works

1. `readiness.py collect` lists the apps, the stack and file signals, and writes a findings template.
2. The agent judges each criterion: `pass`, `partial`, `fail`, `na` or `unknown`, with evidence and rationale.
3. `readiness.py score` computes the levels, the level of each app, the shortest path to the next level and the ranked plan. It keeps the history; `--fail-on-regression` can gate a CI job.
4. `readiness.py render` writes the reports. `briefs` writes one brief per action and `tickets.json`. `portfolio` shows each repository’s level and how close it is to the next one.

You can also look up a rule without running an audit. From the root of this skill’s source repository:

```bash
python3 skills/agent-readiness/scripts/readiness.py explain loop-single-test --lang en
```

To include the findings from an audit, add `--results` followed by the path to its `.agent-readiness/results.json` file.

The script does the arithmetic and the agent judges each criterion. The level can be recomputed exactly, and every status comes with its reason.

## Contribute

Reports of a wrong result on a real repository are the most useful contribution. See [CONTRIBUTING.md](CONTRIBUTING.md), the [changelog](CHANGELOG.md) and the [security policy](SECURITY.md).

```bash
python3 -m unittest discover -s tests
```

## Credits and licence

Code under the [MIT licence](LICENSE). The Atlas criteria come from [sdlc.edebost.com](https://sdlc.edebost.com) under CC BY 4.0 (see [NOTICE](NOTICE)).

Ideas borrowed from Factory Agent Readiness (repository and application scopes, 80% gate), the Red Hat Developer Hub agent-readiness skill (review before fixing, new assessment as proof), agent-next/agent-ready and the OpenHands readiness report.
