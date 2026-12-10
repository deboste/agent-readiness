# agent-readiness

A skill for AI coding agents that measures how ready a repository is for agents, then helps close the gaps.

- **Scale**: the [Atlas AI SDLC foundations](https://sdlc.edebost.com/fr/fondations/). 11 pillars, 6 levels (0 to 5), 69 criteria. A level is reached at 80 % of its points, if every lower level is reached.
- **Extensions**: 25 more criteria (agent harness, monorepo, CI hardening…). Assessed and shown apart by default, counted with `profile=extended`.
- **Scope**: one app, a monorepo with several apps (a level per app), or several repositories (portfolio).
- **Any stack, any tool**: criteria describe outcomes, not tools. Tool names are examples, and a newer or renamed tool counts the same. The agent reads the repository and judges; a small script (Python standard library, no network) collects leads and does the arithmetic.
- **Evidence**: every status cites a file and line, a command result or a URL.
- **Reports**: Markdown, self-contained HTML, JSON, PDF. Full, summary or gaps. English or French.
- **Explanations**: why each criterion matters for an agent, why it got its status, what blocks the next level. Ask the agent, or run `readiness.py explain`.
- **Remediation**: prioritised plan, fixes on a branch, tickets, or briefs for other agents.

Version française : [README.fr.md](README.fr.md).

## Install

Claude Code (plugin):

```
/plugin marketplace add deboste/agent-readiness
/plugin install agent-readiness@atlas-sdlc
```

Codex, OpenCode, Cursor, Gemini CLI, Claude Code and other agents that read Agent Skills:

```bash
npx skills add deboste/agent-readiness --skill agent-readiness
```

Pi:

```bash
pi install git:github.com/deboste/agent-readiness
```

By hand: copy `skills/agent-readiness/` to `.agents/skills/` in the repository (or `~/.agents/skills/`). Claude Code reads `.claude/skills/`.

Requirements: git and Python 3 (tested on 3.12 and later). Optional: `gh`, `glab` or `az` for forge data; a Chromium-based browser for PDF.

## Use

Ask the agent, in English or French:

- "Assess the agent readiness of this repository."
- "Mesure la préparation aux agents de ce dépôt, rapport HTML en français."
- "Agent readiness of `apps/api` only, security and CI pillars, gaps report."
- "What blocks level 3? Fix what you can on a branch."
- "Why does the pre-commit hooks criterion fail, and why does it matter?"

Or call it by name: `/agent-readiness:agent-readiness` (Claude Code plugin), `$agent-readiness` (Codex), `/skill:agent-readiness` (Pi).

## Options

| Option | Values | Default |
|---|---|---|
| `profile` | `atlas`, `extended` | `atlas` |
| `pillars` | `env,loop,tests,quality,sec,ci,ctx,obs,gov,tasks,product` | all |
| `access` | `files`, `forge`, `exec`, `external`, `interview` | `files`, plus `forge` when its CLI is signed in |
| `report` | `full`, `summary`, `gaps` | `full` |
| `formats` | `md`, `html`, `json`, `pdf` | `md,html` |
| `lang` | `en`, `fr` | the user's language |
| `target` | 1 to 5 | next level |
| `unknown` | `exclude`, `fail` | `exclude` |
| `fix` | `plan`, `apply`, `tickets`, `briefs` | `plan` |

Access levels: `files` reads only. `forge` reads branch rules, CI runs, pull requests and tickets through the forge CLI. `exec` runs the repository's own install, lint and test commands. `external` reads tickets, observability and analytics through the tools of the session. `interview` asks you the questions no file can answer.

Team defaults, disabled criteria, overrides and team criteria go in `.agent-readiness.json`: see [customization](skills/agent-readiness/references/customization.md).

## How it works

1. `readiness.py collect` lists the apps, the stack and file signals, and writes a findings template.
2. The agent judges each criterion: `pass`, `partial`, `fail`, `na`, `unknown`, with evidence and one sentence of rationale.
3. `readiness.py score` computes levels, per-app levels, the shortest path to the next level and the ranked plan.
4. `readiness.py score` also keeps a history (`history.jsonl`): the next report shows what improved, what regressed and the trend, and `--fail-on-regression` can gate a CI job.
5. `readiness.py render` writes the reports. `briefs` writes one brief per action and `tickets.json`. `portfolio` sums up several repositories.

Output goes to `.agent-readiness/` in the assessed repository.

Example on a fictional monorepo (two apps, one library): [report.md](examples/acme/report.md), [report.html](examples/acme/report.html).

## The scale

| Level | Name | Meaning |
|---|---|---|
| 0 | Opaque | The agent reads the code but cannot run or verify it. |
| 1 | Runnable | The agent builds the project and runs the tests. |
| 2 | Locally verifiable | The agent verifies and fixes its own work locally. |
| 3 | Guardrailed | The agent ships mergeable PRs under guardrails. |
| 4 | Fast and observable | The agent verifies runtime behaviour, across several parallel tasks. |
| 5 | Self-maintaining | Agents fix drift continuously and follow their changes to production. |

A check counts whether it runs in CI or in a local gate: one documented, deterministic command that every change must pass, with its result reported by each change: the pull request, or the commit for a team that commits straight to trunk. At least 16 of the last 20 changes must report it. The skill judges what the gate runs, not where it runs. Independent enforcement (required checks on the main branch) is measured at level 3.

The scale is a proposal, not a standard or a certification.

## Develop

```bash
python3 -m unittest discover -s tests
```

```bash
claude plugin validate . --strict
```

## Credits and licence

Code under MIT. The 69 Atlas criteria come from [sdlc.edebost.com](https://sdlc.edebost.com) (CC BY 4.0).
Ideas borrowed from Factory Agent Readiness (repository and application scopes, 80 % gate), the Red Hat Developer Hub agent-readiness skill (review before fixing, new assessment as proof), agent-next/agent-ready and the OpenHands readiness report.
