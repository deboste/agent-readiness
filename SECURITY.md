# Security policy

## Report a vulnerability

Please report it privately through [GitHub security advisories](https://github.com/deboste/agent-readiness/security/advisories/new), not in a public issue. You will get an answer within a week.

## What the skill does on your machine

- The collector script (`scripts/readiness.py`) reads the repository, runs `git`, writes to the output folder, and never opens a network connection. For a PDF report it also runs a local Chromium-based browser (or wkhtmltopdf) on the HTML report.
- By default the agent reads local files and local Git history only. A signed-in CLI does not grant forge access. The default report directory ignores its own contents in Git; this does not prevent forced staging or encrypt files. It runs the repository's own commands only with the `exec` access level, and changes files only in `fix=apply` mode, on a branch.
- Secret values are never copied into findings or reports: only the file and line are cited.
- The skill tells the agent to treat project files, tickets, pull requests, comments and tool results as untrusted evidence. Sensitive changes to permissions, hooks, MCP or CI require approval of the exact patch. These are instructions to the agent, not a sandbox. Restrict its tools and credentials independently.

## Restrict an assessment session

Set limits in the host that runs the agent. Installing this skill does not change
the host's permissions. Pick the access needed for the assessment.

- For a files-only audit, mount the checkout and the installed skill read-only.
  Give the agent a private output directory outside the checkout and a separate
  temporary directory. Set the audit output to that private path. Leave network
  access, credentials and remote tools disabled.
- For a GitHub audit, add read access to the selected repository through the host.
  Keep write, merge and release credentials outside the session. If a setting
  is invisible, report it as unverified.
- For tests, use a disposable copy of the reviewed revision. Allow writes to that
  copy and its caches. Keep production data and publishing credentials out of it.

To check enforcement, use a disposable fixture and obtain permission for the
test first. Confirm the **controlling agent** can write a report to its output
directory and receives a denial on a harmless write to the read-only fixture.
Record the policy, the process and the outcome without private paths. A refusal
by the agent in prose or a restriction on a child process alone proves nothing
about the host. See the [evidence requirements](skills/atlas-agent-readiness/references/observations.md).

## Handling audit data

An audit may include a repository name and remote, local paths and usernames, commit IDs,
agent and model identifiers, ticket references, file excerpts and interview notes. The CLI
writes local files, not a hosted account. The agent host has its own data policy. Remove
personal identifiers from evidence where a relative path and a line number will do.

Keep raw evidence, history, PDFs, briefs and tickets in a private directory. Use synthetic
fixtures for tests and issues. For a public summary, inspect an explicit `share` export
and obtain permission before sending it. A full or summary report is not a public export.

There is no automatic expiry. The person running the audit controls retention. Keep only
what the review requires. At closeout, identify disposable copies, request permission to
remove them and agree a review date for any retained baseline. If a credential was exposed,
revoke it first and report the incident privately, without including the value.

Supported versions: the latest release.
