# Reports

`RD` stands for `python3 <skill directory>/scripts/readiness.py`.

## Files written

| File | Written by | Content |
|---|---|---|
| `<out>/work/evidence.json` | `collect` | Units, stack, signals, git facts. Input for the assessment. |
| `<out>/work/findings.json` | `collect`, then you | One entry per criterion with status, evidence, rationale, fix. |
| `<out>/results.json` | `score` | Level, rates, per-app levels, path to the next level, ranked actions. Source of every report. |
| `<out>/history.jsonl` | `score` | One line per recorded assessment: date, commit, level, rates per level and per pillar, status of every criterion. |
| `<out>/report.md` | `render` | Markdown report. Reads well in a pull request or a wiki. |
| `<out>/report.html` | `render` | An offline reader with an overview, evidence, actions, searchable criteria and history when available. Choose light or dark mode, or print the report. |
| `<out>/report.json` | `render` | Results for tools, reduced to the overview in summary mode. |
| `<out>/report.pdf` | `render` | Printed from the HTML page. |
| `<out>/briefs/`, `briefs.md`, `tickets.json` | `briefs` | See [remediation.md](remediation.md). |

Keep results private by default. Review evidence, paths and internal names before committing or sharing anything.

The footer shows the version that rendered the report. When it differs from the version
that assessed the repository, Method shows the original assessment version. Rendering
leaves the recorded version, revision, date, history and scores intact.

The HTML overview highlights at most two items. Assessor priorities come first. Empty
slots can show existing actions under their own titles, without changing their rank or
assigning a new risk. At level 5 the gauge uses level 5 points only. The repository profile
below it covers all pillars. Expand a component below the profile to inspect its evidence.

## Report types

`RD render --results <out>/results.json --out <out> --formats md,html --report <type>`

- `full`: the verdict and the gap to the next level, the actions that close it, the change since the previous assessment, pillars, apps (monorepo only), the other actions by level, every criterion with its finding and evidence, method.
  The method identifies the executor, task and stopping point. Look under the corresponding
  criteria for attempts, handoffs and maintenance history. Evidence details distinguish
  verified preparation from observed merges and releases.
- `summary`: internal overview without hidden findings or other actions, including in the embedded data and JSON. Visible next steps may name internal files.
- `gaps`: same as `full`, but the criterion detail keeps only what fails, is partial or is unverified. For the people who will do the work.

- `share`: only the selected groups, in a **new directory**, with no project text, names, paths,
  history, links, evidence excerpts or metadata. Confirm the recipient and groups first:
  `RD render --results <out>/results.json --out <new-directory> --report share --include level,checks --formats md,html,json`.
  `level` includes provisional status, `coverage` includes status counts, `checks` includes sources for
  setup, launch, behavior and focused testing. These may themselves disclose posture. Inspect the files
  before sending. No PDF, custom names or automatic transmission. Never share the internal directory.

For a README badge, include `level` and request `svg` explicitly. For example:

```text
RD render --results <out>/results.json --out <new-directory> --report share --include level --formats md,svg
```

This produces `report.md` and `badge.svg` offline. The badge shows the assessed level, including
provisional or unknown status, never a simulation. The SVG omits the rubric version, links and project metadata.
Check the rubric in the assessment report before comparing levels across releases.
After review and approval, put both files in a public folder such as `docs/readiness/` and adapt
this snippet to the published level and paths:

```md
[![Agent Readiness: Level 2/5][badge]][assessment]

[badge]: docs/readiness/badge.svg
[assessment]: docs/readiness/report.md
```

Identify it as a self-assessment. Add the date and revision only if approved for publication.
Refresh the badge, alt text and report together after reassessment. No service updates them.

For internal reports, `--name` changes the file base name (`--name readiness-2026-Q1`). `--lang` switches every label to that language: levels, pillars, criterion titles and questions, generic fixes. Findings and rationales stay in the language they were written in.
The type applies to the Markdown, the HTML page and the PDF. In HTML, `gaps` only presets the status filter: the reader can still show every criterion.

In the HTML report, open the assessment details for the commit, access and calculation.
Select a pillar or the next level’s gaps to filter the scored criteria. Remove the scope
filter to include team checks. Open an action’s details to see the finding, evidence per
application and suggested fix. Expand the verification guide for examples and the criterion
ID. Search also matches evidence, fixes and per-app notes, ignoring accents.

In `full` and `gaps` HTML reports, use **Action plan → Simulate fixes** when there are
scored gaps. Start with the suggested plan or choose individual criteria. As with
`score --simulate`, a selection assumes the known failures and partial results pass
in all affected apps. Missing evidence still blocks prerequisites. Team checks are
not selectable. The selection lasts until you reload the page; it never changes the
audit, history, PDF or shared output.

## PDF

`render` prints the HTML page with a Chromium-based browser found on the machine (Chrome,
Chromium, Edge, Brave), or with `wkhtmltopdf`. Set `AGENT_READINESS_BROWSER` to a browser
binary to choose one. When none is found, the command says so: tell the user to open
`report.html` and print to PDF, or use a PDF tool of the session if there is one. Do not
install a browser for this.

## Reading the results

- `rubric` identifies the scoring rules. Compare only assessments with the same rules.
- `level.achieved` is the numeric floor. Read `level.state` first: `unknown` is not a measured zero
  and is omitted from portfolio level statistics. `below` means level 1 was not validated;
  `blocked` indicates Opaque. `met` means one or more levels were achieved.
- `level.provisional` flags a missing prerequisite or more than 20 % unverified points.
- `levels[].required` and `pending`: known deficiencies and missing proof, respectively.
  `checks` qualifies setup, launch, behavior and focused testing separately. Proof counts include one observation per scored
  application for app criteria and one per repository for shared criteria, not points.
- `levels[]`: rate per level, with points, maximum and unverified share.
- `pillars[]`: rate per pillar and counts per status.
- `components[]` optionally lists each parent application, role, reason, and observations.
  Full and gaps reports flag local gaps for a passing or exempt parent. Recheck a surface
  verdict and explain any remaining difference. Only applications receive a level.
  Summary and share exports omit component details.
- `apps[]`: level per app in a monorepo. The repository level uses mean points on app-scoped criteria, but every app must meet each prerequisite.
- `path[]`: for the next level (and up to the target), the points missing, the `minimal_set` of criteria selected for the shortest plan, and `to_verify`.
  `min_changes` counts the fewest criteria that could cover the gap from their actual
  remaining points, before grouping related fixes. Required criteria come first, then the
  largest remaining gains, preserving plan order on ties. `null` means no positive gap or insufficient verified fixes. Unverified apps are
  listed under `to_verify` even when another app passed the same criterion.
  `check_ci_first` flags a partial CI result within one point of the threshold when
  forge access was not used. It is a prompt to inspect the reason, not a score change.
- `actions[]`: every failing or partial criterion, ranked by level and prerequisite, with `hint` and `mode` (`auto`, `guided`, `human`).
  `blocks_next_level` now means a known unmet prerequisite, not every gap at the next level.
  Use `role` (`required`, `threshold`, `extra`) for the next plan. `work` includes `investigate`
  for read-only evidence gathering. `briefs --modes`
  filters on `work`. Rendering a saved result preserves its original plan. Findings keep their original language.
- `priorities[]`: up to two risk items and one autonomy item with assessor-supplied project impact.
  If an older assessment has none, review it rather than inferring urgency from its score.
- `strategies`: optional projections, not history entries. See [remediation.md](remediation.md).
- `previous`: the last comparable assessment, with `improved`, `regressed`, `added`, and the pillars that moved.
- `history[]`: date, commit, level, rate, assessor and skill version of the last 24 comparable assessments, this one included.
- `assessor`: the agent and model that judged, when the findings name them.

## Comparing over time and gating CI

`score` keeps the history itself. Each run appends one line to `<out>/history.jsonl` and
compares with the last comparable line (same repository, scored apps, rules, access, profile, pillar filter and policy for
unverified criteria). The reports then show what changed since the previous assessment, the
pillars that moved, a table of the last assessments and, in the HTML report, the curve of the
share of points.

- Re-scoring a clean commit replaces the last comparable entry only if it has the same
  commit and recorded agent and model. A change in either field (including a missing
  value on one side) keeps both entries. The CLI and reports flag the comparison:
  `previous.assessor_changed` is true even with `--previous`. Review the evidence;
  the regression gate still checks for lost points. Two unnamed assessors cannot be
  distinguished. Different access,
  scope, rules, proof sources or per-criterion coverage start distinct series. A remote identifies a repository, otherwise its local
  path does. Older rows without scope remain in the file but are never inferred to match.
  Re-score archived findings before explicit comparison. Use separate output folders per scope;
  the shared history does not protect individual reports against overwriting.
- `--history <file>` puts the history elsewhere (a shared folder, another repository).
  `--no-history` reads and writes nothing. `--previous <results.json>` compares with a file
  you choose.
- `RD history --out <out>` prints the recorded assessments. `--json` gives the raw lines.

```
RD score --findings <out>/work/findings.json --out <out> --fail-under 2 --fail-on-regression
```

Exit code 3 when the level is under `--fail-under` or when a counted Atlas criterion lost points
since the previous assessment. Team checks are reported separately and never trigger this gate. The script only counts: a CI job needs a filled `findings.json`, so run
the assessment with a headless agent in the job, or supply private inputs to the comparison action. A
level that moves because the judgment changed is noise: keep the same rubric, access and,
when you can, the same model between runs. Name the agent and the model in `assessor` at the
top of `findings.json`, e.g. `"assessor": {"agent": "name", "model": "version"}`.
Omit unknown fields. The report and history carry this information.

For an archive without Git metadata, `collect` cannot identify a commit. If you have
verified the source revision independently, record its full SHA in `repo.commit` in
`findings.json` before scoring. Keep the archive checksum with the private evidence.
Refresh the [scope fingerprint](observations.md) before you record any observations. Leave the commit unset if uncertain.

## Replaying a saved assessment

`validate` and `score` still accept `agent-readiness/findings@1` and `findings@2` with
their original decision rules. Version 0.18 creates `findings@3` with five additional
decisions. Keep old evidence intact. Run `collect` in a fresh
private directory and assess again for the new baseline. Never relabel an old file. The
histories stay separate, even at the same commit, and `--previous` rejects a comparison across
these rules. Keep portfolios on one rules fingerprint too. For a calculation replay, keep the same findings, configuration and options and
use `--no-history`. Compare statuses, points and levels, not timestamps or prose.

## Several repositories

`RD portfolio a/results.json b/results.json --out <dir>` writes `portfolio.md` and
`portfolio.json`: level per repository, points at the next level (`next_level`, `next_rate`), the floor of the mean level, the weakest pillar, and
the criteria that block the most repositories. Fix those first: one shared template or one
platform change often closes them everywhere.

Each row shows the change since that repository's previous assessment and flags a report
older than 30 days. The output directory keeps its own `history.jsonl`, one line per day:
run `portfolio` into the same directory each time and the report lists the earlier portfolios
(number of repositories, mean level, mean rate). `--no-history` turns it off.

## What to say in chat

Lead with the level and its meaning. Then the facts that explain it, the shortest path to the
next level, what stays unverified, and the file links. Do not paste the report.

New assessments write findings@5 with Atlas v6. Atlas v4 and v5 retain their original rules. Findings@4 keep the v3 observation rules.
With an explicit incompatible baseline, score writes results, omits numerical deltas
and exits 4. Inspect `comparison.reasons` and `comparison.criteria` for changes to
rules, profile, scope or evidence. A regression still exits 3 with --fail-on-regression.
The possible level assumes missing evidence succeeds. It cannot override a known
failed prerequisite. Keep that upper bound separate from the demonstrated level. Use [scoped observations](observations.md).
Older findings (1 through 3) replay their recorded decisions. Never change a schema
label to upgrade an audit. Start a new baseline when rules, profile, scope or access change.
