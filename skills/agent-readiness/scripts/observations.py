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


MISSION = {"sec-agent-permissions", "env-task-access", "loop-independent-task"}
MAINTENANCE = "gov-maintenance-agents"
SCOPED = MISSION | {MAINTENANCE}
STAGES = ("assigned", "started", "changed", "verified", "delivered")
BLOCKERS = ("none", "repository", "permissions", "harness", "decision", "unknown")


def mandate(data):
    """Keep the executor and task separate from both assessor and repository state."""
    return hashlib.sha256(
        json.dumps([data.get("controller"), data.get("execution")], sort_keys=True).encode()
    ).hexdigest()


def distinct(items):
    return (
        isinstance(items, list)
        and bool(items)
        and all(isinstance(s, str) and s.strip() for s in items)
        and len({s.strip() for s in items}) == len(items)
    )


def valid_plan(plan):
    return (
        isinstance(plan, dict)
        and all(text(plan, k) for k in ("profile", "task", "acceptance", "stop", "environment", "reserved"))
        and distinct(plan.get("operations"))
    )


def check_attempts(claim, status):
    attempts = claim.get("attempts")
    if not isinstance(attempts, list) or not attempts or not all(isinstance(a, dict) for a in attempts):
        return "record every attempt, including abandoned work"
    if (
        not distinct([a.get("source") for a in attempts])
        or claim.get("total") != len(attempts)
        or type(claim.get("total")) is not int
    ):
        return "give each attempt a distinct source and reconcile with the original total"
    for attempt in attempts:
        if (
            attempt.get("stage") not in STAGES
            or attempt.get("blocker") not in BLOCKERS
            or attempt.get("intervention")
            not in ("none", "automated", "planned", "clarification", "technical", "takeover", "unknown")
        ):
            return "record stage, blocker and intervention for every attempt"
        if status in ("pass", "partial") and (
            attempt["intervention"] == "unknown" or attempt["blocker"] in ("decision", "unknown")
        ):
            return "technical handoff, unresolved decision or unexplained interruption"
    last = attempts[-1]
    if status == "fail":
        if (
            last["stage"] == "delivered"
            or last["blocker"] not in ("repository", "harness")
            or claim.get("reproduced") is not True
        ):
            return "a delivery failure requires a reproducible project or harness blocker"
        return
    if status not in ("pass", "partial"):
        return
    handoff = any(a["intervention"] in ("technical", "takeover") for a in attempts)
    if handoff != (status == "partial"):
        return "a verified delivery with a technical handoff is partial"

    if (
        last["stage"] != "delivered"
        or last["blocker"] != "none"
        or not all(claim.get(k) is True for k in ("representative", "accepted", "checks_passed", "controls_intact"))
        or not text(claim, "test")
        or claim.get("before") != "failed"
        or claim.get("after") != "passed"
    ):
        return (
            "verify delivery against the agreed acceptance checks and repeat the failing test without relaxing controls"
        )


def check_scope(cid, claim, data, status):
    passed = status == "pass"
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", str(claim.get("date"))):
        return "give the observation date as YYYY-MM-DD"
    try:
        day = dt.date.fromisoformat(str(claim.get("date")))
        if day > dt.datetime.now(dt.timezone.utc).date():
            return "observation cannot be in the future"
    except ValueError:
        return "give the observation date as YYYY-MM-DD"
    if cid == MAINTENANCE:
        if not passed:
            return
        changes = claim.get("interventions")
        if (
            not isinstance(changes, list)
            or len(changes) < 3
            or not all(
                isinstance(c, dict)
                and text(c, "cause")
                and text(c, "check")
                and c.get("verified") is True
                and c.get("kind") in ("dependencies", "other")
                and c.get("trigger") in ("request", "event", "schedule")
                for c in changes
            )
        ):
            return "provide three verified maintenance changes with cause, check and trigger"
        if data.get("rubric") == "atlas-v6":
            plan = data.get("execution")
            profile = plan.get("profile") if isinstance(plan, dict) and text(plan, "profile") else None
            if not profile or claim["subject"] != data.get("controller") or len(changes) != 3:
                return "use the last three attempts by the assessed executor and profile"
            for change in changes:
                if change.get("profile") != profile or change.get("handoff") is not False:
                    return "identify the same profile and rule out technical handoffs for each change"
                try:
                    when = dt.date.fromisoformat(str(change.get("date")))
                except ValueError:
                    return "date each maintenance change"
                if when.isoformat() != change.get("date") or when > day:
                    return "maintenance dates must precede or match the observation date"
        if (
            not distinct([c.get("source") for c in changes])
            or len({c["cause"].strip().casefold() for c in changes}) < 2
            or not any(c["kind"] == "other" for c in changes)
        ):
            return "need distinct changes, two causes and maintenance beyond dependency updates"
        return
    plan = data.get("execution")
    if not valid_plan(plan) or claim["subject"] != data.get("controller") or claim.get("mandate") != mandate(data):
        return "identify the actual executor and bind the observation to the same profile, task and environment"
    if cid == "loop-independent-task":
        return check_attempts(claim, status)
    if status not in ("pass", "fail", "partial"):
        return
    if cid == "env-task-access":
        results = claim.get("operations")
        if (
            not isinstance(results, dict)
            or set(results) != set(plan["operations"])
            or not all(
                isinstance(x, dict)
                and x.get("result") in ("success", "denied", "untried")
                and type(x.get("handoff")) is bool
                and text(x, "source")
                for x in results.values()
            )
        ):
            return "record each required operation, source and technical handoff"
        if status == "fail":
            if not any(x["result"] == "denied" for x in results.values()):
                return "show the policy denial that prevented delivery"
        elif not all(x["result"] == "success" for x in results.values()) or any(
            x["handoff"] for x in results.values()
        ) != (status == "partial"):
            return "a technical handoff on an otherwise successful operation requires partial"
    if cid == "sec-agent-permissions" and passed:
        if (
            not text(claim, "tool")
            or not text(claim, "operation")
            or not text(claim, "boundary")
            or claim.get("allowed") != "success"
            or claim.get("reason") != "policy"
            or not distinct([claim.get("positive_source"), claim["source"]])
        ):
            return "pair the denial with an allowed control using the same executor, tool and operation"


def validate(cid, finding, data):
    """Return a problem for unsupported claims. Independent partial evidence remains usable."""
    claim = finding.get("observation")
    passed = finding.get("status") == "pass"
    if (
        data.get("rubric") == "atlas-v6"
        and passed
        and cid in ("env-task-access", "loop-independent-task", "obs-reproduce-failure")
    ):
        apps = {a["path"] for a in data.get("apps", []) if a.get("scored", True)}
        if len(apps) > 1:
            sources = claim.get("app_sources") if isinstance(claim, dict) else None
            if not isinstance(sources, dict) or set(sources) != apps or not all(text(sources, app) for app in apps):
                return (
                    "cite evidence in observation.app_sources for every scored app or assess the covered app separately"
                )
    scoped = data.get("rubric") in ("atlas-v4", "atlas-v5", "atlas-v6") and cid in SCOPED
    if scoped and claim is None and (passed or (cid in MISSION and finding.get("status") in ("fail", "partial"))):
        return "record a scoped observation for this verdict or mark it unknown"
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
        total, verified = stats["total"], stats["before"]
        short = data.get("rubric") == "atlas-v6" and total < 20
        if short and (band or passed) and (total < 10 or claim.get("history_complete") is not True):
            return "need the last 20 integrations or a confirmed complete history of 10 to 19"
        if passed and ((not short and total != 20) or 5 * verified < 4 * total):
            return "need 80% verified before integration on the tested revision"
        if finding.get("basis") == "verified_sample_half_to_under_threshold" and not (
            (short or total == 20) and 2 * verified >= total and 5 * verified < 4 * total
        ):
            return "sample does not establish at least half and less than 80% verified"
        if finding.get("basis") == "verified_sample_below_half":
            upper = verified + stats["unknown"] if short else stats["upper"]
            if 2 * upper >= (total if short else 20):
                return "missing records could change the verdict"
    if scoped:
        issue = check_scope(cid, claim, data, finding.get("status"))
        if issue:
            return issue
    if not passed:
        return
    if (cid in REQUIRED or scoped) and not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", str(repo.get("commit"))):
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
    if rows is None:
        return None
    stats = sample(rows)
    if (
        data.get("rubric") == "atlas-v6"
        and data["findings"]["ci-on-push"]["observation"].get("history_complete") is True
    ):
        stats["upper"] = stats["before"] + stats["unknown"]
    return stats


def delegation(data, plan, findings):
    result = {
        key: findings[cid]["status"]
        for key, cid in (
            ("access", "env-task-access"),
            ("boundary", "sec-agent-permissions"),
            ("delivery", "loop-independent-task"),
        )
    }
    if valid_plan(plan) and text(data, "controller"):
        result.update({key: plan[key] for key in ("profile", "environment", "task", "stop")})
        result["executor"] = data["controller"]
    claim = data["findings"].get("loop-independent-task", {}).get("observation") or {}
    if result["delivery"] == "unknown" and (
        not isinstance(claim, dict)
        or validate("loop-independent-task", data["findings"].get("loop-independent-task", {}), data)
    ):
        return result
    attempts = claim.get("attempts")
    if attempts:
        result.update(
            attempts=len(attempts),
            delivered=sum(a["stage"] == "delivered" for a in attempts),
            stage=attempts[-1]["stage"],
            blocker=attempts[-1]["blocker"],
            first_blocker=next((a["blocker"] for a in attempts if a["blocker"] != "none"), "none"),
            handoffs=sum(a["intervention"] in ("technical", "takeover") for a in attempts),
        )
    return result
