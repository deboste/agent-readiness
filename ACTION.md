# Compare Atlas Agent Readiness audits in GitHub Actions

[Français](ACTION.fr.md) · [Install the skill](README.md#install)

Run the skill on two revisions of the same repository. Keep the filled
`work/findings.json` files private. Use a trusted job to make them available in
the runner workspace as `audit/current.json` and `audit/previous.json`. The step
below runs offline on Linux with Python 3.9+. It does not run an agent or inspect
the repository. It scores the evidence you supply with the audit’s Atlas rubric.

The example pins version 0.25.1. It reads Atlas v3, v4 and v5 audits. Use the same rubric for both assessments. Exit code 4 means the audits cannot be compared.

```yaml
# Under jobs.<job>.steps, after retrieving both protected files
- uses: deboste/agent-readiness@28cc48ad78c7a2c69fcceb8dfdbfe78151f4149a # v0.25.1
  id: readiness
  with:
    findings: audit/current.json
    baseline: audit/previous.json
    lang: en
- name: Check that the shareable badge exists
  env:
    BADGE: ${{ steps.readiness.outputs.badge }}
  run: test -s "$BADGE"
```

Omit `baseline` to score just one audit. Use findings@5 (Atlas v4 or v5) or findings@4 (Atlas v3) with the same repository,
app scope, evidence coverage, profile and access. Paths are relative to the
workspace, without symlinks. Each input is limited to 32 MiB. Custom criteria
and project configuration files are outside this action's scope.

The step fails on invalid evidence, incompatible baselines or a regression on any
counted criterion, even if the level stays the same. It writes the level to the
job summary. Outputs are `level` (0–5 or unknown), `regressed` (true, false, incomparable or
unchecked), and `badge` (runner path to a level-only SVG). Review the badge before
publishing it. The action uploads nothing. Use a trusted workflow with read-only
permissions. Never expose private inputs to fork jobs or rely on a PR author's
self-reported evidence to authorize a release.

[See the working CI example with synthetic inputs](.github/workflows/ci.yml)
