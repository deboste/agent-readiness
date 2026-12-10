# Customising the assessment

A team changes the assessment with one file at the repository root: `.agent-readiness.json`.
The skill's own files stay untouched, so updates of the skill keep working.

## Example

```json
{
  "profile": "atlas",
  "lang": "fr",
  "target_level": 3,
  "unknown": "exclude",
  "pillars": [],
  "apps": [
    {"path": "apps/web", "name": "web", "kind": "app"},
    {"path": "apps/api", "name": "api", "kind": "app"},
    {"path": "packages/ui", "kind": "lib", "scored": false}
  ],
  "exclude": ["vendor/**", "**/generated/**"],
  "exclude_dirs": ["third_party"],
  "disable": ["x-sec-dast"],
  "overrides": {
    "product-experiments": {"status": "na", "reason": "Internal tool, no experiments by design."}
  },
  "criteria": [
    {
      "id": "acme-license-header",
      "pillar": "gov",
      "level": 2,
      "scope": "repo",
      "needs": "files",
      "title": {"en": "License header", "fr": "En-tête de licence"},
      "question": {"en": "Does every source file carry the license header?", "fr": "Chaque fichier source porte-t-il l'en-tête de licence ?"},
      "pass": "A lint rule or a CI step enforces the header. Partial when it is documented but not enforced.",
      "signals": ["acme_header"],
      "fix": {"effort": "S", "mode": "auto", "hint": {"en": "Add the header check to the linter configuration.", "fr": "Ajouter la vérification de l’en-tête à la configuration du linter."}}
    }
  ],
  "signals": {
    "acme_header": {"content": [{"in": ["code"], "re": "SPDX-License-Identifier"}]}
  },
  "count_custom": false
}
```

`title`, `question` and `fix.hint` take one text per language. A plain string is used for every language. Write each language from the meaning, not as a word-for-word translation of the other one.

## Keys

| Key | Effect |
|---|---|
| `profile` | `atlas` (69 criteria count) or `extended` (the 25 extensions count too). |
| `lang` | Report language, `en` or `fr`. |
| `target_level` | Level the action plan aims at. |
| `threshold` | Share of points that validates a level. Default 0.8. Changing it breaks comparison with other teams. |
| `unknown` | `exclude` or `fail`: how unverified criteria count. |
| `pillars` | Restrict the assessment to these pillar ids. Empty means all. |
| `apps` | The units to assess. Replaces automatic discovery. `kind`: `app` or `lib`. `scored: false` lists a unit without scoring it. |
| `exclude`, `exclude_dirs` | Paths or directory names the collector skips. |
| `disable` | Criterion ids removed from the assessment. |
| `overrides` | A fixed status for a criterion, with a `reason`. Shown as overridden in the report. Use it for a documented team decision, not to hide a gap. |
| `criteria` | Team criteria. Required: `id`, `pillar`, `level`, `title`, `question`, `pass`. Optional: `scope` (`repo` or `app`), `needs`, `na`, `signals`, `fix`. Text fields accept a string or `{"en": …, "fr": …}`. |
| `signals` | Extra file or content patterns, usable in `criteria[].signals`. |
| `count_custom` | `true` makes team criteria count in the level. Default `false`: they are assessed and shown apart, so the level stays comparable. |

Command-line options win over the file. Ids must be unique; prefix team criteria with the team or company name.

## Signals

A signal is a lead for the assessor, never a verdict.

```json
"my_signal": {
  "paths": ["mise.toml", ".github/workflows/*.yml", "/docs/adr/**"],
  "content": [{"in": ["ci", "tasks"], "re": "trivy|grype"}]
}
```

- `paths`: a pattern without `/` matches a file name anywhere. With `/`, it matches from the root or from any directory. A leading `/` anchors at the root. `**` crosses directories.
- `content`: a case-insensitive regular expression searched in a group of files. Groups: `manifests`, `ci`, `hooks`, `tasks`, `agentcfg`, `agentdocs`, `docs`, `lintcfg`, `depcfg`, `infra`, `code`.
- The built-in list is in `criteria/signals.json`. A tool the skill does not know is not a failure: the assessor still reads the repository. Add a signal when the same tool comes back often.

## Writing a good criterion

- One practice, phrased as a yes or no question.
- `pass` says what makes it pass and what makes it partial, in terms a reader can check.
- `na` says when it cannot apply.
- Pick the level by what the practice enables: 1 the agent can run the project, 2 it can verify its work locally, 3 the pipeline and rules frame it, 4 feedback is fast and production is observable, 5 the system maintains itself.
- `needs` says what proof is required: `files`, `exec`, `forge`, `external`, `team`.

## Changing the model itself

Forking is possible: `criteria/atlas.json`, `criteria/extensions.json` and `criteria/model.json`
are plain JSON. A fork loses comparison with the Atlas scale and with the self-assessment
on sdlc.edebost.com. Prefer `disable`, `overrides` and team criteria.
