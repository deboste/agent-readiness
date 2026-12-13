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

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/report-en-dark.png">
    <img src="docs/assets/report-en-light.png" width="820" alt="HTML report of a fictional monorepo: level 2 of 5, Locally verifiable, with the score of each level against the 80% threshold">
  </picture>
</p>

Your agent reads the repository and judges each criterion of the [Atlas AI SDLC foundations](https://sdlc.edebost.com/en/foundations/): 11 pillars, levels 0 to 5. It cites a file, a command or a link for every status, gives the level, and lists the shortest set of actions to reach the next one. Then it can fix the gaps on a branch, open tickets, or write briefs for other agents.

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

Open your agent in the repository and ask:

```
Assess the agent readiness of this repository.
```

The agent collects facts, judges each criterion, then writes the reports to `.agent-readiness/` and gives you a short summary. A first assessment takes a few minutes on a small repository, longer on a large monorepo.

More requests:

- "Agent readiness of `apps/api` only, security and CI pillars, gaps report."
- "What blocks level 3? Fix what you can on a branch."
- "Why does the pre-commit hooks criterion fail, and why does it matter?"
- "Create the tickets to reach level 2."
- "Compare the readiness of these three repositories."

You can also call it by name: `/agent-readiness:agent-readiness` (Claude Code plugin), `$agent-readiness` (Codex), `/skill:agent-readiness` (Pi).

## What you get

- **A level per repository and application.** Atlas requires 80% at each level. Each app must meet its own prerequisites. Repository checks apply to all apps. Missing evidence leaves the level unconfirmed.
- **Evidence for every status.** A file and line, a command result or a URL, plus one sentence of rationale.
- **Compare options.** “What could the agent do alone after approval? What if we only fix the API tests?” Compare projected levels with the actual result. Each priority explains the consequence for your project.
- **Share an excerpt.** “Prepare a copy with the level and verified checks, without the repository name.” The `share` mode writes only selected groups to a new directory. The `summary` report remains internal.
- **Examples and checks.** Open a criterion to see why it matters, what partial and insufficient results look like, and how to verify the change. Ask “Which part can you do, and what needs an administrator?”
- **Reports.** Markdown, self-contained HTML (light and dark, printable), JSON, PDF. In English or French. Jump from an action to its evidence, or see only the gaps that count towards the next level.
- **History.** Each assessment is kept. The next report shows what improved, what regressed and the trend.
- **Fixes.** On a branch, as tickets, or as briefs for other agents. Never without your go-ahead.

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

The script does the arithmetic and the agent judges each criterion. The level can be recomputed exactly, and every status comes with its reason.

## Contribute

Reports of a wrong result on a real repository are the most useful contribution. See [CONTRIBUTING.md](CONTRIBUTING.md), the [changelog](CHANGELOG.md) and the [security policy](SECURITY.md).

```bash
python3 -m unittest discover -s tests
```

## Credits and licence

Code under the [MIT licence](LICENSE). The Atlas criteria come from [sdlc.edebost.com](https://sdlc.edebost.com) under CC BY 4.0 (see [NOTICE](NOTICE)).

Ideas borrowed from Factory Agent Readiness (repository and application scopes, 80% gate), the Red Hat Developer Hub agent-readiness skill (review before fixing, new assessment as proof), agent-next/agent-ready and the OpenHands readiness report.
