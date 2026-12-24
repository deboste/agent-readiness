"""Validate scoped observations. Never interpret prose or grant points from detected files."""

import datetime as dt
import hashlib
import json
import re

REQUIRED = {"ci-on-push", "sec-secret-scanning", "sec-agent-permissions", "tasks-pr-template", "tasks-issue-templates"}


def snapshot(repo, apps):
    fields = {k: repo.get(k) for k in ("commit", "branch", "default_branch", "dirty", "changes")}
    fields["origin"] = repo.get("remote") or repo.get("path")
    fields["apps"] = sorted(a["path"] for a in apps if a.get("scored", True))
    return hashlib.sha256(json.dumps(fields, sort_keys=True).encode()).hexdigest()


def text(d, key):
    return isinstance(d.get(key), str) and bool(d[key].strip())


def before(a, b):
    try:
        end, merge = (dt.datetime.fromisoformat(str(x).replace("Z", "+00:00")) for x in (a, b))
        return end.tzinfo is not None and merge.tzinfo is not None and end < merge
    except (TypeError, ValueError, OverflowError):
        return False


def sample(rows):
    """Count distinct changes, never jobs. Missing observations cannot lower the denominator."""
    if not isinstance(rows, list) or len(rows) > 20:
        raise ValueError("expected up to 20 recent changes")
    revisions = set()
    verified = late = uncertain = 0
    for row in rows:
        if not isinstance(row, dict) or not all(text(row, key) for key in ("revision", "reason", "source")):
            raise ValueError("each change needs revision, reason and source")
        rev = row["revision"]
        if not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", rev) or rev in revisions:
            raise ValueError("expected distinct full change revisions")
        revisions.add(rev)
        if row.get("result") not in ("success", "failed", "skipped", "cancelled", "expired", "unknown", "absent"):
            raise ValueError("use an explicit change outcome")
        if row.get("result") in ("expired", "unknown"):
            uncertain += 1
            continue
        if row.get("result") != "success":
            continue
        if row.get("phase") == "after_push":
            late += 1
            continue
        target = row.get("queue_revision") or rev
        if target != rev and (
            not text(row, "queue_source") or not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", str(target))
        ):
            continue
        if (
            row.get("phase") == "before_integration"
            and row.get("tested_revision") == target
            and row.get("all_required_passed") is True
            and text(row, "run_id")
            and before(row.get("completed_at"), row.get("integrated_at"))
        ):
            verified += 1
    return dict(
        total=len(rows), before=verified, after=late, unknown=uncertain, upper=verified + uncertain + 20 - len(rows)
    )


def validate(cid, finding, data):
    """Return a problem for unsupported claims. Independent partial evidence remains usable."""
    claim = finding.get("observation")
    passed = finding.get("status") == "pass"
    band = cid == "ci-on-push" and str(finding.get("basis")).startswith("verified_sample_")
    if claim is None and not band and not (passed and cid in REQUIRED):
        return
    if not isinstance(claim, dict) or not text(claim, "source"):
        return "add a scoped observation with a redacted source (references/observations.md)"
    repo = data.get("repo")
    if not isinstance(repo, dict) or not (repo.get("remote") or repo.get("path")):
        return "missing repository identity"
    if repo.get("dirty") and not text(repo, "changes"):
        return "missing fingerprint of local changes"
    if claim.get("snapshot") != data.get("snapshot") or claim.get("snapshot") != snapshot(repo, data.get("apps", [])):
        return "observation belongs to a different repository, branch, revision, worktree or app scope"
    if not text(claim, "subject"):
        return "observation needs the subject actually checked"
    if cid == "ci-on-push" and (passed or band or "changes" in claim):
        try:
            stats = sample(claim.get("changes"))
        except ValueError as exc:
            return str(exc)
        if passed and (stats["total"] != 20 or stats["before"] < 16):
            return "need 16/20 verified before integration on the tested revision"
        if finding.get("basis") == "verified_sample_half_to_under_threshold" and not (
            stats["total"] == 20 and 10 <= stats["before"] < 16
        ):
            return "sample does not establish 10 to 15 prior checks"
        if finding.get("basis") == "verified_sample_below_half" and stats["upper"] >= 10:
            return "missing records could change the verdict"
    if not passed:
        return
    if cid in REQUIRED and not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", str(repo.get("commit"))):
        return "identify the full revision under review"
    if cid in ("tasks-issue-templates", "tasks-pr-template"):
        default = data["repo"].get("default_branch")
        if (cid == "tasks-pr-template" or claim.get("route") != "tracker") and (
            not default or claim.get("branch") != default
        ):
            return "verify the template on the forge default branch"
        if claim.get("available") is not True or claim.get("fields_checked") is not True:
            return "verify availability and the actual fields in the creation flow"
        if cid == "tasks-pr-template" and claim.get("automatic") is not True:
            return "an optional PR template alone is partial"
    if cid == "sec-agent-permissions":
        if (
            claim.get("subject") != data.get("controller")
            or claim.get("enforced") is not True
            or claim.get("tested") != "denied"
        ):
            return "provide an enforced limit and observed denial for the controlling process"
    if cid == "sec-secret-scanning":
        if (
            claim.get("clean") != "accepted"
            or claim.get("ordinary_path") is not True
            or claim.get("index") != "detected"
        ):
            return "verify a clean control and staged-only detection in an ordinary clone"
        if (
            claim.get("outgoing") != "detected"
            or claim.get("ref_unchanged") is not True
            or claim.get("server") != "blocked"
        ):
            return "verify outgoing history, unchanged remote ref and separate server rejection"
    if (
        cid == "loop-pre-commit-hooks"
        and claim.get("subject") == "hook"
        and not (claim.get("active") is True and claim.get("executable") is True)
    ):
        return "hook must be active and executable in this clone"
    if cid != "ci-on-push" and claim.get("depends_on") == "ci-on-push":
        gate = data["findings"].get("ci-on-push", {})
        if gate.get("status") != "pass" or validate("ci-on-push", gate, data):
            return "this claim depends exclusively on an unverified integration check"


def notes(data):
    rows = (data["findings"].get("ci-on-push", {}).get("observation") or {}).get("changes")
    return sample(rows) if rows is not None else None
