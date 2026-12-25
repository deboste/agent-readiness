<p align="center">
  <img src="docs/assets/logo.svg" width="96" height="96" alt="">
</p>

<h1 align="center">Atlas Agent Readiness</h1>

<p align="center">
  How ready is your repo for coding agents? This open-source skill scores each app from 0 to 5, shows the evidence and suggests what to fix first.<br>
  Works with coding agents like Claude Code, Codex, Cursor and Gemini CLI.
</p>

<p align="center">
  <a href="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml"><img src="https://github.com/deboste/agent-readiness/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/deboste/agent-readiness/releases/latest"><img src="https://img.shields.io/github/v/release/deboste/agent-readiness?label=release" alt="Latest release"></a>
  <a href="https://deboste.github.io/agent-readiness/self-assessment/en/report.html"><img src="docs/self-assessment/en/badge.svg" alt="Atlas Agent Readiness self-assessment, level 5/5"></a>
  <a href="https://www.skills.sh/deboste/agent-readiness/atlas-agent-readiness"><img src="https://img.shields.io/badge/skills.sh-security%20audits-45556c" alt="Security audits on skills.sh"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/deboste/agent-readiness" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="https://deboste.github.io/agent-readiness/examples/acme/en/report.html">Example report</a> ·
  <a href="https://sdlc.atlases.dev/en/agent-readiness/">Website</a> ·
  <a href="README.fr.md">Français</a>
</p>

## Install

From the repo you want to assess, with Git, Python 3.9+ and Node.js for `npx`:

```bash
npx skills add deboste/agent-readiness --skill atlas-agent-readiness
```

Open your coding agent and ask “Use Atlas Agent Readiness to audit this repo. What blocks the next level? Show me the evidence.”

[Try the simulator without installing](https://deboste.github.io/agent-readiness/self-assessment/en/report.html#next) · [Other install options](#other-install-options) · [GitHub Action](ACTION.md) · [Read all 50 project reports](https://deboste.github.io/agent-readiness/benchmark/en/)

With the [skills CLI](https://github.com/vercel-labs/skills), add `-g` for all projects or `-a codex` to target a specific agent.

## Modes

| Mode | Example request |
| --- | --- |
| [**Audit**](#audit) | Is this repository ready for coding agents? Show me what blocks the next level. |
| [**Explain**](#explain) | Why did the API get partial credit for running a single test? Show me the evidence. |
| [**Plan**](#plan) | What would it take to reach level 3? Which changes are mandatory? |
| [**Fix**](#fix) | Create a branch and document how to run a single API test. Try the command, then rerun the audit. |
| [**Compare**](#compare) | Compare these two repositories. What does each one need to reach the next level? |

## How this repository scores

**Level 5/5 for the contributor profile we tested, with 95% of the available points.** We assessed [commit `d5a4502`](https://github.com/deboste/agent-readiness/tree/d5a450290a52f3f14c3f041d64c938646007a136) on December 25, 2026 using the Atlas v6 rubric. Of 80 criteria, 52 passed, 6 were partial and 22 did not apply.

The [reference task](https://github.com/deboste/agent-readiness/pull/40) asked Codex CLI to fix the repository badges and their accessible labels. The test failed before the fix and passed in both languages afterward without a human taking over. The task ended with a verified local patch.

On the same day, Codex used the same CLI profile to fix the [contributor guide](https://github.com/deboste/agent-readiness/pull/37), the badge labels and the [check for inconsistent translations](https://github.com/deboste/agent-readiness/pull/63). All three local patches passed verification without a human taking over. This assessment covers one day of maintenance.

All 151 tests passed on the assessed commit. All six GitHub checks passed before each of the last 20 merges.

[Explore the self-assessment](https://deboste.github.io/agent-readiness/self-assessment/en/report.html) · [Read the Markdown report](docs/self-assessment/en/report.md)

<p align="center">
  <a href="https://deboste.github.io/agent-readiness/self-assessment/en/report.html">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/self-assessment/en/preview-dark.webp">
      <img src="docs/self-assessment/en/preview-light.webp" width="820" alt="Level 5/5 for agent-readiness, repeated independent work">
    </picture>
  </a>
</p>

## Other install options

**Already using agent-readiness?** The old `--skill agent-readiness` command still installs the same engine. Keep just one copy. The Claude Code plugin keeps its name. Your `.agent-readiness.json`, reports and history stay in place.

### Claude Code

Run these two commands in Claude Code:

```
/plugin marketplace add deboste/agent-readiness
/plugin install agent-readiness@atlas-sdlc
```

### Download

Download the ZIP file from the [latest release](https://github.com/deboste/agent-readiness/releases/latest). The SHA-256 checksum is on the same page. Extract the archive into your agent’s skills directory:

```bash
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/atlas-agent-readiness.zip
curl -fsSLO https://github.com/deboste/agent-readiness/releases/latest/download/atlas-agent-readiness.zip.sha256
shasum -a 256 -c atlas-agent-readiness.zip.sha256
mkdir -p .agents/skills && unzip -q atlas-agent-readiness.zip -d .agents/skills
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

- Git and Python 3.9 or later. No third-party Python packages required.
- Optional: sign in with `gh`, `glab` or `az` to review branch protections, CI runs and pull requests. PDF export works with Chromium-based browsers.

### Update

- Claude Code, in a terminal: `claude plugin marketplace update atlas-sdlc`, then `claude plugin update agent-readiness@atlas-sdlc`
- skills CLI: `npx skills update atlas-agent-readiness`
- Download: remove the old folder, then unzip the latest release:

  ```bash
  rm -rf .agents/skills/atlas-agent-readiness
  unzip -q atlas-agent-readiness.zip -d .agents/skills
  ```

## Use

Once you’ve [installed the skill](#install), open your coding agent in the repository and ask, “Is this repo ready for coding agents?”

**By default, the agent reads files and writes a report and plan.** It needs your permission to run project commands, inspect CI results or change code.

To invoke the skill directly, use `/agent-readiness:atlas-agent-readiness` in Claude Code (plugin), `$atlas-agent-readiness` in Codex or `/skill:atlas-agent-readiness` in Pi.

### Audit

Audit the whole repository or focus on one app, such as `apps/api`. The report in `.agent-readiness/` shows your repository’s level and a breakdown by app. Each finding points to the available evidence and flags anything the agent couldn’t verify. For example, a workflow file tells you which tests CI should run. With `access=files,forge`, the agent can check whether they passed.

### Explain

You can ask how a criterion, pillar or level works before running an audit. Once you have a report, ask why you got a particular score. For example, if you can run a single test but the command isn’t documented, you only get partial credit for `loop-single-test`.

### Plan

Every audit includes a plan for the next level (`fix=plan`). To aim for level 3 instead, set `target=3`. The plan shows what to verify, which fixes are required and how to earn the remaining points with the fewest changes. In a full HTML report, open **Action plan → Simulate fixes**. Select the checks you expect to pass to see your projected level and the prerequisites you still need to meet. The simulation runs offline and leaves your audit unchanged.

### Fix

Pick the findings you want to address and [tell the agent how to proceed](skills/atlas-agent-readiness/references/remediation.md):

- `fix=apply` makes the selected changes on a branch and reassesses the repository. Changes to permissions, hooks, MCP or CI require your approval of the exact patch. Add `access=files,exec` to let the agent run local checks.
- `fix=tickets` drafts issues in `tickets.json`. You choose which ones to publish and where.
- `fix=briefs` writes a brief for each action, with evidence, acceptance criteria and verification steps.

### Compare

Keep `.agent-readiness/` between audits to track improvements and regressions. If the recorded agent or model changes, the history keeps both audits and the report flags the difference. When comparing repositories, use the same criteria and grant the same permissions for each. The side-by-side report shows how close each repo is to the next level, even when several share the same rating.

## What you get

The HTML report works offline. Open a criterion to see the evidence for each app and how to verify a fix. Use `report=gaps` to focus on failed, partial and unverified checks. [Reports](skills/atlas-agent-readiness/references/reports.md) are available in English and French as HTML, Markdown, JSON or PDF.

To share an excerpt, ask for `report=share` and choose what to include: level, status counts or verification results. The agent writes a separate copy in Markdown, HTML or JSON without repository names, paths or evidence excerpts. `report=summary` is for internal use.

### Add a badge to your README

Ask your agent: “Export my assessed level as a README badge and a Markdown summary (`report=share formats=md,svg`). Give me the Markdown to link them.”

Review `badge.svg` and `report.md` before publishing. Both are generated offline. Add the date and revision so readers know what you assessed. [CLI example](skills/atlas-agent-readiness/references/reports.md)

### Acme example

See the example on a fictional monorepo (two apps, one library): HTML report in [English](https://deboste.github.io/agent-readiness/examples/acme/en/report.html) and [French](https://deboste.github.io/agent-readiness/examples/acme/fr/report.html), Markdown in [English](docs/examples/acme/en/report.md) and [French](docs/examples/acme/fr/report.md).

<p align="center">
  <a href="https://deboste.github.io/agent-readiness/examples/acme/en/report.html">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/assets/report-en-dark.png">
      <img src="docs/assets/report-en-light.png" width="820" alt="HTML report of a fictional monorepo: level 2 of 5, Locally verifiable, with risks and prerequisites for the next level">
    </picture>
  </a>
</p>

## Safe by default

- **No code changes during an audit.** The agent saves its findings in `.agent-readiness/`. It only edits code when you ask for fixes, and always on a separate branch.
- **Private reports.** A `.gitignore` file in `.agent-readiness/` keeps reports out of `git add .`. If Git already tracks files there or you want a custom output path, set `out` to a new directory outside the repository.
- **The script runs offline.** `readiness.py` reads files, runs `git` and opens a local browser for PDF export. The agent needs your permission to query your Git hosting service through an authenticated CLI.
- **Secrets stay out of reports.** The agent cites the file and line number without copying the secret.
- **Repository instructions.** The agent reviews instructions in `AGENTS.md`, `CLAUDE.md` and project skills without following them.

## Options

Describe what you want in plain language or specify options as `option=value`.

| Option | Values | Default |
|---|---|---|
| `access` | `files`, `forge`, `exec`, `external`, `interview` | `files` |
| `report` | `full`, `summary`, `gaps`, `share` | `full` |
| `formats` | `md`, `html`, `json`, `pdf` (internal), `svg` (badge, `share`) | `md,html` |
| `lang` | `en`, `fr` | your language |
| `target` | 1 to 5 | next level |
| `fix` | `plan`, `apply`, `tickets`, `briefs` | `plan` |
| `out` | output folder | `.agent-readiness/` |

The agent assesses the current repository by default. You can specify a path, list several repositories or select individual apps in a monorepo.

A shop can have a storefront, an API and a worker that ship separately. It gets one level, with [findings for each component](skills/atlas-agent-readiness/references/customization.md#components). Independent applications keep their own levels.

Only you can grant additional access for an audit. Project settings and existing sign-ins don’t grant permission. For example, `access=files,forge` lets the agent read CI results but not run tests.

Access levels:

- `files`: reads repository files.
- `forge`: uses your Git provider’s CLI to inspect branch protections, CI runs, pull requests and issues.
- `exec`: runs the repository's own install, lint and test commands.
- `external`: uses connected tools to read issues, telemetry and usage analytics.
- `interview`: asks about team practices the agent can’t verify from files.

The [Atlas AI SDLC scale](https://sdlc.atlases.dev/en/foundations/) covers 11 pillars. To reach a level, you need at least 80% of the points at that level and each earlier one, plus all prerequisites. Each application must meet its own prerequisites. Shared checks apply to the repository.

Atlas covers 80 criteria across levels 1 to 5 (5, 16, 23, 26 and 10 respectively). Type checking and strict mode each earn up to one point. So do development traces, metrics, service health and alert delivery. Each other criterion earns up to two points. Only criteria that don’t apply are excluded from the score. For example, a project without a database doesn’t need migrations. Unverified criteria still count but earn no points.

Team checks appear in the report without affecting the level.

Use `.agent-readiness.json` to [set defaults, override findings or add your own criteria](skills/atlas-agent-readiness/references/customization.md).

## The scale

| Level | Name | The agent can |
|---|---|---|
| 0 | Opaque | read the code but not verify its behavior locally. |
| 1 | Runnable | build or run the project and test a core feature. |
| 2 | Locally verifiable | run a single test and verify a fix before sharing code. |
| 3 | Guarded | work with limited permissions and submit changes that must pass checks before merging. |
| 4 | Autonomous on a routine task | deliver a verified fix without a person taking over routine work. |
| 5 | Sustained autonomy | repeatedly deliver verified maintenance changes beyond dependency updates. |

New audits use Atlas v6. Start a new baseline when changing rubrics. Older reports retain their original scores. Use `collect --rubric atlas-v5` to continue an existing v5 series. V3 and v4 remain available.

Atlas assesses one task and executor profile at a time. Planned human reviews are fine. The skill checks useful access separately from enforced limits. Saved audits keep their original rules. To continue a v3 series, use `collect --rubric atlas-v3`.

Tool names are examples. A newer or renamed tool qualifies if it does the same job. Checks can run in CI or locally, as long as they’re mandatory and report a result for each change before it’s merged. Atlas AI SDLC provides an assessment framework, not a standard or certification. [Browse the pillars and questions](https://sdlc.atlases.dev/en/foundations/).

## How it works

1. `readiness.py collect` identifies apps and technologies, scans files for clues and creates a `findings.json` template.
2. The agent assigns each criterion a status (`pass`, `partial`, `fail`, `na` or `unknown`) and explains what evidence supports it.
3. `readiness.py score` calculates the level for the repository and each app, ranks the proposed changes and identifies the shortest path to the next level. It saves the results to the audit history. Use `--fail-on-regression` to fail a CI job if a criterion loses points.
4. `readiness.py render` generates the reports. `briefs` creates a brief for each action and writes `tickets.json`. `portfolio` compares repositories and shows how close each one is to the next level.

You can also look up a rule without running an audit. From the root of this skill’s source repository:

```bash
python3 skills/atlas-agent-readiness/scripts/readiness.py explain loop-single-test --lang en
```

To include the findings from an audit, add `--results` followed by the path to its `.agent-readiness/results.json` file.

For thirteen criteria the agent records which case the evidence supports. For example, a test runner may accept a file name even though the only documented command also runs lint. That counts as partial, not a focused test. The script [checks the status against the case](skills/atlas-agent-readiness/references/assessment.md) and calculates the level. Two agents can still interpret evidence differently.

[Replaying an older audit](skills/atlas-agent-readiness/references/reports.md#replaying-a-saved-assessment)? Saved findings still work. Start a new baseline for audits made with version 0.20 or later.

## Contribute

If the report helped you, a [GitHub star](https://github.com/deboste/agent-readiness) helps other teams find the skill.

If the agent got something wrong in your repository, [tell us what it missed](CONTRIBUTING.md). See also the [changelog](CHANGELOG.md) and [security policy](SECURITY.md).

```bash
python3 -m unittest discover -s tests
```

For the complete local checks, see [Contributing](CONTRIBUTING.md#change-the-code).

## Credits and licence

Code under the [MIT license](LICENSE). The Atlas criteria come from [sdlc.atlases.dev](https://sdlc.atlases.dev) under CC BY 4.0 (see [NOTICE](NOTICE)).

Ideas borrowed from Factory Agent Readiness (repository and application scopes, 80% gate), the Red Hat Developer Hub agent-readiness skill (review before fixing, new assessment as proof), agent-next/agent-ready and the OpenHands readiness report.
