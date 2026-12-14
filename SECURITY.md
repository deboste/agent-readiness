# Security policy

## Report a vulnerability

Please report it privately through [GitHub security advisories](https://github.com/deboste/agent-readiness/security/advisories/new), not in a public issue. You will get an answer within a week.

## What the skill does on your machine

- The collector script (`scripts/readiness.py`) reads the repository, runs `git`, writes to the output folder, and never opens a network connection. For a PDF report it also runs a local Chromium-based browser (or wkhtmltopdf) on the HTML report.
- By default the agent reads local files and local Git history only. A signed-in CLI does not grant forge access. The default report directory ignores its own contents in Git; this does not prevent forced staging or encrypt files. It runs the repository's own commands only with the `exec` access level, and changes files only in `fix=apply` mode, on a branch.
- Secret values are never copied into findings or reports: only the file and line are cited.
- The skill tells the agent to treat project files, tickets, pull requests, comments and tool results as untrusted evidence. Sensitive changes to permissions, hooks, MCP or CI require approval of the exact patch. These are instructions to the agent, not a sandbox. Restrict its tools and credentials independently.

Supported versions: the latest release.
