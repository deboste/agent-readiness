"""Delivery evidence independent of the Atlas score. No commands, network or file writes."""

import datetime as dt
import hashlib
import json
import re

import observations

DEPLOY = re.compile(
    r"(?:^|/)(?:[\w.-]*wrangler[\w.-]*\.(?:toml|jsonc?)|fly\.toml|vercel\.json|netlify\.toml|"
    r"app\.ya?ml|Procfile|Dockerfile(?:\..+)?|[\w.-]+\.service|serverless\.ya?ml)$",
    re.I,
)
GUIDE = re.compile(r"(?:^|/)(?:AGENTS|README|[^/]*(?:release|deploy|runbook)[^/]*)\.md$", re.I)
SHIPS = re.compile(r"deploy|shipp|release|publish|independent|indépend|déploi|livr|publi", re.I)
SOURCE = re.compile(r"\.(?:js|ts|mjs|jsx|tsx|py|rs|go|java|rb|php|cs|kt)$")
KINDS = ("configured", "executed", "blocking", "restored")
OPERATIONS = ("prepare", "merge", "release")


def candidates(files, apps, read, manifests):
    """Keep manifest candidates visible even when root detection folded them away."""
    selected = {a["path"] for a in apps if a.get("scored", True)}
    roots = {f.split("/")[0] for f in files if "/" in f and not f.startswith(".")}
    units = {}

    def add(path, reason, file):
        unit = units.setdefault(path, {"path": path, "scored": path in selected, "sources": {}})
        if reason == "deployment":
            unit.setdefault("targets", []).append(file)
        unit["sources"].setdefault(reason, file)

    for f in files:
        parent, _, base = f.rpartition("/")
        if DEPLOY.search(f):
            add(parent or ".", "deployment", f)
        if base in manifests or any(base.endswith(s) for s in manifests if s.startswith(".")):
            add(parent or ".", "manifest", f)
    # Guides provide leads only. Never keep their contents or interpret instructions.
    guides = sorted(
        (f for f in files if GUIDE.search(f) and ("/" not in f or re.search(r"deploy|release|runbook", f, re.I))),
        key=lambda f: (f.count("/"), len(f), f),
    )
    for f in guides[:32]:
        for i, line in enumerate(read(f)[:64000].splitlines(), 1):
            if not SHIPS.search(line) or not re.search(
                r"deploy|indépend|independent|déploi|release|ships?|livraison|publish", line, re.I
            ):
                continue
            words = set(re.findall(r"[\w.-]+", line.lower()))
            for name in (
                words | ({"public"} if "pages" in words else set()) | ({"edge"} if "workers" in words else set())
            ):
                if name in roots and name not in ("docs", "tests", "examples", "tools", "scripts"):
                    add(name, "guide", f"{f}:{i}")
    return [units[k] for k in sorted(units)]


def diagnostics(files, read):
    """Bounded triage. Names, imports and repeated blocks are leads, never removal advice."""
    source = sorted(f for f in files if SOURCE.search(f))
    signatures, hints, symbols, imports, dependencies = {}, [], {}, {}, {}
    references = set()
    for f in source[:300]:
        text = read(f)[:64000]
        lines = text.splitlines()
        if len(lines) >= 500:
            hints.append(("size", f, 1))
        for i in range(0, len(lines), 40):
            section = lines[i : i + 40]
            if sum(bool(re.match(r"\s*(?:if|elif|else if|case|while|for|except|catch)\b", v)) for v in section) >= 10:
                hints.append(("branches", f, i + 1))
        for i in range(0, len(lines) - 11, 12):
            block = "\n".join(x.strip() for x in lines[i : i + 12])
            if len(block) < 250:
                continue
            first = signatures.setdefault(hashlib.sha256(block.encode()).digest(), f"{f}:{i + 1}")
            if first != f"{f}:{i + 1}":
                hints.append(("duplicate", f, i + 1, first))
                break
        for name in re.findall(r"\b_[A-Za-z]\w*\b", text):
            symbols[name] = symbols.get(name, 0) + 1
        for match in re.finditer(r"^\s*(?:async )?def (_[A-Za-z]\w*)\(", text, re.M):
            imports[match[1]] = (f, text.count("\n", 0, match.start()) + 1)
        references.update(
            re.findall(r"""(?:from\s+|import\s+|(?:import|require)\(\s*)['"]((?:@[\w.-]+/)?[\w.-]+)""", text)
        )
    for name, location in imports.items():
        if symbols.get(name) == 1:
            hints.append(("single_reference", *location))
    for f in sorted(f for f in files if f.split("/")[-1] == "package.json")[:50]:
        try:
            package = json.loads(read(f))
        except (ValueError, RecursionError):
            continue
        deps = package.get("dependencies") if isinstance(package, dict) else None
        if isinstance(deps, dict):
            dependencies[f] = len(set(deps) - references)
    hints.extend(("unseen_imports", f, count) for f, count in dependencies.items() if count)
    return {
        "sampled_files": min(300, len(source)),
        "source_files": len(source),
        "leads": hints[:60],
        "total": len(hints),
    }


def date(value):
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        return None


def validate(records, data, scored):
    if not isinstance(records, list):
        return ["delivery_evidence must be a list"]
    problems = []
    for i, item in enumerate(records):
        prefix = f"delivery_evidence[{i}]"
        if not isinstance(item, dict) or not all(
            isinstance(item.get(k), str) and item[k].strip()
            for k in ("unit", "source", "revision", "date", "kind", "result", "snapshot")
        ):
            problems.append(prefix + ": missing evidence fields")
            continue
        day = date(item["date"])
        if (
            item["kind"] not in KINDS + OPERATIONS
            or item["result"] not in ("yes", "no")
            or item["unit"] not in scored
            or not observations.text(data, "controller")
            or not observations.valid_plan(data.get("execution"))
            or item.get("mandate") != observations.mandate(data)
            or item["snapshot"] != observations.snapshot(data["repo"], data["apps"])
            or item["snapshot"] != data.get("snapshot")
            or item["revision"] != data["repo"].get("commit")
            or (data["repo"].get("dirty") and not observations.text(data["repo"], "changes"))
            or not re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", item["revision"])
            or not day
            or day > dt.datetime.now(dt.timezone.utc).date()
        ):
            problems.append(prefix + ": check unit, date, revision, snapshot, mandate, kind and result")
    return problems


def check_units(units):
    if not isinstance(units, list):
        return ["unit_review must be a list"]
    for unit in units:
        if (
            not isinstance(unit, dict)
            or not observations.text(unit, "path")
            or unit.get("decision") not in ("review", "shared", "excluded")
        ):
            return ["unit_review: identify each path as review, shared or excluded"]
        if unit["decision"] != "review" and not observations.text(unit, "reason"):
            return ["unit_review: justify grouping or excluding a candidate"]
    return []


def summary(data, findings):
    records = data.get("delivery_evidence", [])
    info = {"records": [{k: r[k] for k in ("unit", "revision", "date", "kind", "result")} for r in records]}
    info["unresolved"] = sum(c["decision"] == "review" for c in data.get("unit_review", []))
    entry = data["findings"].get("gov-maintenance-agents", {})
    if findings.get("gov-maintenance-agents", {}).get("status") == "pass":
        changes = entry["observation"]["interventions"]
        days = [date(x.get("date")) for x in changes]
        info.update(changes=len(changes), causes=len({x["cause"].strip().casefold() for x in changes}))
        if all(days) and max(days) <= dt.datetime.now(dt.timezone.utc).date():
            info["period"] = [min(days).isoformat(), max(days).isoformat()]
    return info


def labels(fr):
    return dict(
        zip(
            OPERATIONS + KINDS,
            (
                ("Préparation", "Fusion", "Publication", "Configuration", "Exécution", "Blocage", "Restauration")
                if fr
                else ("Preparation", "Merge", "Release", "Configuration", "Execution", "Enforcement", "Recovery")
            ),
        )
    )


def lines(res):
    fr = res["lang"] == "fr"
    info = res.get("delivery_evidence", {})
    status = {c["id"]: c["status"] for c in res["criteria"]}
    rows = []
    if info.get("unresolved"):
        n = info["unresolved"]
        rows.append(
            f"Périmètres à confirmer : {n}. Les résultats ne couvrent que le périmètre évalué."
            if fr
            else f"Application boundaries to review: {n}. Results cover only the assessed scope."
        )
    branch_featured = any(
        item["id"] == "ci-branch-protection" and item["reason"] == "risk" and item["impact"]
        for item in res.get("priorities", [])[:2]
    )
    if not branch_featured and status.get("ci-branch-protection") in ("fail", "partial", "unknown"):
        rows.append(
            "Fusion autonome à vérifier. La protection complète de la branche n’est pas démontrée."
            if fr
            else "Check before merging autonomously. Full branch protection is unverified."
        )
    return rows


def maintenance(res):
    fr = res["lang"] == "fr"
    info = res.get("delivery_evidence", {})
    rows = []
    if "changes" in info:
        count, causes = info["changes"], info["causes"]
        period = (" au " if fr else " to ").join(info.get("period", []))
        if fr:
            rows.append(f"Maintenance : {count} interventions, {causes} causes. " + (period or "Période non vérifiée."))
        else:
            rows.append(f"Maintenance: {count} changes, {causes} causes. " + (period or "Time span unverified."))
        if period and info["period"][0] == info["period"][1]:
            rows.append(
                "Une seule journée observée. La régularité reste à vérifier."
                if fr
                else "Only one day observed. Consistency over time is unverified."
            )
    return " ".join(rows)


def operation_states(res):
    fr = res["lang"] == "fr"
    records = res.get("delivery_evidence", {}).get("records", [])
    parts = []
    units = {a["path"] for a in res["apps"] if a.get("scored", True)}
    for key in OPERATIONS:
        evidence = [r for r in records if r["kind"] == key]
        values = {r["result"] for r in evidence}
        if not values and key == "prepare" and res.get("delegation", {}).get("delivery") == "pass":
            state = "correction vérifiée" if fr else "verified fix"
        elif not values:
            state = "non vérifiée" if fr else "unverified"
        elif len(values) > 1:
            state = "résultats mixtes" if fr else "mixed results"
        elif "yes" in values:
            state = "observée" if fr else "observed"
        else:
            state = "refus observé" if fr else "denial observed"
        if evidence and units - {r["unit"] for r in evidence}:
            state += " (périmètre partiel)" if fr else " (partial coverage)"
        parts.append((labels(fr)[key], state))
    return parts


def operation_summary(res):
    fr = res["lang"] == "fr"
    parts = [label + (" : " if fr else ": ") + state for label, state in operation_states(res)]
    return " / ".join(parts) + (
        ". Ces constats ne donnent aucun droit." if fr else ". Observations grant no permissions."
    )


def receipt_details(res):
    fr = res["lang"] == "fr"
    rows = []
    records = res.get("delivery_evidence", {}).get("records", [])
    comparisons = []
    for row in records:
        answer = ("oui" if fr else "yes") if row["result"] == "yes" else ("non" if fr else "no")
        rows.append((row["unit"], labels(fr)[row["kind"]], answer, row["date"], row["revision"][:10]))
    for item in res.get("comparison", {}).get("technical", []):
        statuses = res["model"]["statuses"]
        label = "Même méthode de vérification" if fr else "Same verification method"
        comparisons.append(
            f"{label} ({item['id']}) / {statuses[item['before']]} {'puis' if fr else 'then'} {statuses[item['after']]}"
        )
    if records or comparisons:
        return dict(operations=operation_states(res) if records else [], records=rows, comparisons=comparisons)
    return None


def receipts(res):
    details = receipt_details(res)
    if not details:
        return []
    rows = [operation_summary(res)] if details["records"] else []
    rows.extend(" / ".join(row) for row in details["records"])
    return rows + details["comparisons"]


def question_groups(res):
    """Use only published criterion labels and verdicts, never raw observations."""
    if res.get("rubric") not in ("atlas-v4", "atlas-v5", "atlas-v6"):
        return []
    fr = res["lang"] == "fr"
    criteria = {c["id"]: c for c in res["criteria"] if c["counted"]}
    groups = [
        ("La demande est-elle claire ?", "Is the request clear?", ("ctx-ticket-acceptance", "ctx-agent-instructions")),
        ("Comment vérifier le changement ?", "How can the agent verify a change?", ("loop-single-test", "tests-unit")),
        (
            "Où l’agent doit-il s’arrêter ?",
            "Where must the agent stop?",
            ("sec-agent-permissions", "ci-branch-protection"),
        ),
        ("Comment corriger un échec ?", "How can the agent recover?", ("obs-reproduce-failure", "ci-rollback")),
    ]
    rows = []
    for french, english, keys in groups:
        parts = []
        for key in keys:
            if key in criteria:
                row = criteria[key]
                parts.append((row["title"], row["status"]))
        if parts:
            rows.append((french if fr else english, parts))
    return rows


def questions(res):
    separator = " : " if res["lang"] == "fr" else ": "
    statuses = res["model"]["statuses"]
    rows = []
    for question, parts in question_groups(res):
        answers = [title + separator + statuses[status].lower() for title, status in parts]
        rows.append(question + " " + " / ".join(answers))
    return rows
