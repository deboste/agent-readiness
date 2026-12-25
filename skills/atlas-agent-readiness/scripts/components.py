"""Optional application diagnostics. These observations never participate in scoring."""

import re

import observations


def path_ok(path):
    return (
        isinstance(path, str)
        and bool(path.strip())
        and not re.search(r"[\\:\x00-\x1f]", path)
        and not set(path.split("/")) & {"", ".", ".."}
    )


def declarations(records, apps):
    """One parent per diagnostic. A shared path may be reviewed for different apps."""
    if not isinstance(records, list):
        raise ValueError("components must be a list")
    seen, paths, result = set(), set(), []
    for index, record in enumerate(records):
        label = f"components[{index}]"
        if not isinstance(record, dict) or set(record) - {"id", "path", "role", "app", "reason"}:
            raise ValueError(label + ": use only id, path, role, app and reason")
        key = record.get("id")
        path = record.get("path")
        app = record.get("app", apps[0] if len(apps) == 1 else None)
        if not isinstance(key, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", key) or key in seen:
            raise ValueError(label + ": expected a unique component id")
        if not path_ok(path) or path in apps or not isinstance(app, str) or app not in apps or (app, path) in paths:
            raise ValueError(label + ": use a distinct relative path and a scored parent app")
        if not all(observations.text(record, field) for field in ("role", "reason")):
            raise ValueError(label + ": describe the role and justify membership before scoring")
        seen.add(key)
        paths.add((app, path))
        result.append(dict(record, app=app, findings={}))
    return result


def validate(data, apps, criteria):
    records = data.get("components", [])
    if not records:
        return [] if isinstance(records, list) else ["components must be a list"]
    if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
        return ["components must be a list of objects"]
    try:
        if any(not isinstance(row.get("app"), str) for row in records):
            return ["each component needs a scored parent app"]
        declarations([{k: v for k, v in row.items() if k != "findings"} for row in records], apps)
    except ValueError as error:
        return [str(error)]
    allowed = {c["id"] for c in criteria if c["origin"] == "atlas" and c["scope"] == "app"}
    for index, record in enumerate(records):
        label = f"components[{index}].findings"
        entries = record.get("findings", {})
        if not isinstance(entries, dict):
            return [label + ": expected an object keyed by application criterion"]
        for key, item in entries.items():
            if key not in allowed or key not in data["findings"]:
                return [label + ": use an assessed application criterion"]
            if not isinstance(item, dict) or set(item) - {"status", "rationale", "evidence", "proof"}:
                return [label + ": use only status, rationale, evidence and proof"]
            status = item.get("status")
            if status not in ("pass", "partial", "fail", "unknown", "na") or not observations.text(item, "rationale"):
                return [label + ": provide a verdict and rationale"]
            if status not in ("unknown", "na") and not observations.text(item, "evidence"):
                return [label + ": cite evidence for the observation"]
            access = {"files": "files", "ci": "forge", "run": "exec"}
            proof = item.get("proof", "files")
            if "evidence" in item and not isinstance(item["evidence"], str):
                return [label + ": evidence must be text"]
            used = data.get("access", ["files"])
            if not isinstance(used, list) or proof not in tuple(access) or access[proof] not in used:
                return [label + ": proof must match the access used"]
    return []


def diagnostics(data, criteria, findings):
    """Compare to the actual parent, never to the aggregate of unrelated products."""
    coverage = {c["id"]: c["coverage"] for c in criteria if c.get("coverage")}
    rows = []
    for component in data.get("components", []):
        gaps = []
        for key, item in component.get("findings", {}).items():
            parent = findings[key]
            if "apps" in parent:
                parent = parent["apps"][component["app"]]
            if item["status"] in ("partial", "fail", "unknown") and parent["status"] in ("pass", "na"):
                gaps.append(dict(id=key, coverage=coverage[key]))
        rows.append(dict(component, findings=component.get("findings", {}), gaps=gaps))
    return rows


def overview(res):
    fr = res["lang"] == "fr"
    items = res.get("components", [])
    if not items:
        return []
    names = {c["id"]: c["title"] for c in res["criteria"]}
    count = len(items)
    lines = [
        f"Composants inclus : {count}. Seules les applications reçoivent un niveau."
        if fr
        else f"Components in scope: {count}. Only applications receive a level."
    ]
    for item in items:
        for kind, label in (
            ("surface", "Verdict de l’application à revoir" if fr else "Review the application verdict"),
            ("representative", "Limite du parcours testé" if fr else "Workflow coverage gap"),
        ):
            gaps = [names[g["id"]] for g in item["gaps"] if g["coverage"] == kind]
            if gaps:
                lines.append(f"{item['id']} / {label} / " + ", ".join(gaps))
    return lines
