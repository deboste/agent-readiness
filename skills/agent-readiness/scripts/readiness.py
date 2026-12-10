#!/usr/bin/env python3
"""agent-readiness: collect evidence, score findings, render reports.

Standard library only. Makes no network call. Reads the target repository,
writes only to the output directory it is given.

  readiness.py collect   --repo PATH --out DIR      evidence.json + findings.json template
  readiness.py validate  --findings FILE            check the findings the agent filled in
  readiness.py score     --findings FILE --out DIR  results.json (levels, pillars, actions)
  readiness.py render    --results FILE --out DIR   report.md / .html / .json / .pdf
  readiness.py briefs    --results FILE --out DIR   one brief per action + tickets.json
  readiness.py portfolio RESULTS... --out DIR       summary across repositories
  readiness.py catalogue [--lang fr]                print the criteria as Markdown
"""
import argparse
import datetime
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

VERSION = "0.3.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
CRIT_DIR = SKILL_DIR / "criteria"
ASSETS = SKILL_DIR / "assets"
CONFIG_NAME = ".agent-readiness.json"
STATUSES = ("pass", "partial", "fail", "na", "unknown")
MAX_FILES = 80000
MAX_BYTES = 200_000
GROUP_CAP = {"code": 3000}
DEFAULT_GROUP_CAP = 500
EFFORT_ORDER = {"S": 0, "M": 1, "L": 2}
HISTORY_NAME = "history.jsonl"
HISTORY_SHOWN = 24
STALE_DAYS = 30


# ---------------------------------------------------------------- utilities

def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def run(cmd, cwd=None, timeout=30):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, errors="replace")
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def tr(value, lang):
    if isinstance(value, dict):
        return value.get(lang) or value.get("en") or next(iter(value.values()), "")
    return value or ""


def die(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(2)


def glob_re(pattern):
    anchored = pattern.startswith("/")
    pat = pattern.lstrip("/")
    out, i = "", 0
    while i < len(pat):
        if pat.startswith("**/", i):
            out += "(?:.*/)?"
            i += 3
        elif pat.startswith("**", i):
            out += ".*"
            i += 2
        elif pat[i] == "*":
            out += "[^/]*"
            i += 1
        elif pat[i] == "?":
            out += "[^/]"
            i += 1
        else:
            out += re.escape(pat[i])
            i += 1
    return ("^" if anchored else "(?:^|/)") + out + "$"


def compile_globs(patterns):
    if not patterns:
        return None
    return re.compile("|".join("(?:%s)" % glob_re(p) for p in patterns), re.I)


def read_text(repo, rel):
    p = Path(repo) / rel
    try:
        if p.stat().st_size > MAX_BYTES:
            with open(p, "rb") as fh:
                return fh.read(MAX_BYTES).decode("utf-8", "ignore")
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


# ---------------------------------------------------------------- catalogue

def load_config(repo, explicit=None):
    p = Path(explicit) if explicit else Path(repo) / CONFIG_NAME
    if p.is_file():
        try:
            return load_json(p)
        except ValueError as exc:
            die("%s is not valid JSON: %s" % (p, exc))
    return {}


def load_catalogue(config=None):
    config = config or {}
    model = load_json(CRIT_DIR / "model.json")
    pillars = {p["id"] for p in model["pillars"]}
    crits = []
    for name in ("atlas.json", "extensions.json"):
        data = load_json(CRIT_DIR / name)
        for c in data["criteria"]:
            c = dict(c)
            c["origin"] = data["origin"]
            crits.append(c)
    for c in config.get("criteria", []):
        c = dict(c)
        c.setdefault("origin", "custom")
        c.setdefault("scope", "repo")
        c.setdefault("needs", "files")
        c.setdefault("signals", [])
        c.setdefault("pass", "")
        c.setdefault("fix", {"effort": "M", "mode": "guided", "hint": ""})
        crits.append(c)
    disabled = set(config.get("disable", []))
    crits = [c for c in crits if c["id"] not in disabled]
    seen = set()
    for c in crits:
        if c["id"] in seen:
            die("duplicate criterion id: " + c["id"])
        seen.add(c["id"])
        if c.get("pillar") not in pillars:
            die("criterion %s: unknown pillar %r" % (c["id"], c.get("pillar")))
        if c.get("level") not in (1, 2, 3, 4, 5):
            die("criterion %s: level must be 1 to 5" % c["id"])
        if c.get("scope") not in ("repo", "app"):
            die("criterion %s: scope must be repo or app" % c["id"])
    return model, crits


def load_signals(config=None):
    data = load_json(CRIT_DIR / "signals.json")
    extra = (config or {}).get("signals", {})
    data["signals"].update(extra)
    return data


# ------------------------------------------------------------------ collect

MANIFESTS = {
    "package.json": "node", "pyproject.toml": "python", "setup.py": "python", "requirements.txt": "python",
    "go.mod": "go", "Cargo.toml": "rust", "pom.xml": "jvm", "build.gradle": "jvm", "build.gradle.kts": "jvm",
    "Gemfile": "ruby", "composer.json": "php", "mix.exs": "elixir", "pubspec.yaml": "dart",
    "Package.swift": "swift", "deno.json": "deno", "build.sbt": "scala",
}
MANIFEST_SUFFIX = {".csproj": "dotnet", ".fsproj": "dotnet", ".tf": "terraform"}
NOT_AN_APP = {"examples", "example", "docs", "doc", "scripts", "tools", "test", "tests", "e2e", "fixtures",
              "testdata", "samples", "sample", "benchmarks", "vendor", "third_party", "templates", "template",
              ".github", "__tests__", "spec", "stubs", "typings", "node_modules"}
APP_DIRS = {"apps", "app", "services", "service", "cmd", "backend", "frontend", "server", "client", "web",
            "api", "mobile", "functions", "lambdas", "workers", "sites", "site", "bff", "gateway", "ui"}
LIB_DIRS = {"packages", "libs", "lib", "crates", "modules", "shared", "common", "internal", "pkg",
            "components", "plugins", "sdk", "sdks", "config", "configs", "tooling"}
LANG_EXT = {
    ".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript", ".jsx": "JavaScript",
    ".mjs": "JavaScript", ".go": "Go", ".rs": "Rust", ".java": "Java", ".kt": "Kotlin", ".cs": "C#",
    ".rb": "Ruby", ".php": "PHP", ".swift": "Swift", ".scala": "Scala", ".ex": "Elixir", ".exs": "Elixir",
    ".dart": "Dart", ".c": "C", ".cc": "C++", ".cpp": "C++", ".h": "C/C++", ".tf": "Terraform",
    ".sql": "SQL", ".sh": "Shell", ".vue": "Vue", ".svelte": "Svelte",
}
FRAMEWORKS = [
    ("Next.js", r'"next"\s*:'), ("React", r'"react"\s*:'), ("Vue", r'"vue"\s*:'), ("Angular", r'"@angular/core"'),
    ("Svelte", r'"svelte"\s*:'), ("Nuxt", r'"nuxt"\s*:'), ("Astro", r'"astro"\s*:'), ("Express", r'"express"\s*:'),
    ("NestJS", r'"@nestjs/core"'), ("Fastify", r'"fastify"\s*:'), ("Hono", r'"hono"\s*:'),
    ("React Native", r'"react-native"\s*:'), ("Expo", r'"expo"\s*:'), ("Electron", r'"electron"\s*:'),
    ("Django", r"\bdjango\b"), ("Flask", r"\bflask\b"), ("FastAPI", r"\bfastapi\b"), ("Rails", r"gem ['\"]rails['\"]"),
    ("Spring Boot", r"spring-boot"), ("Quarkus", r"quarkus"), ("Laravel", r"laravel/framework"),
    ("Symfony", r"symfony/framework-bundle"), ("Phoenix", r":phoenix\b"), ("Gin", r"gin-gonic/gin"),
    ("Echo", r"labstack/echo"), ("Fiber", r"gofiber/fiber"), ("Axum", r"^axum\b"), ("Actix", r"^actix-web\b"),
    ("ASP.NET", r"Microsoft\.AspNetCore|Sdk=\"Microsoft\.NET\.Sdk\.Web\""), ("Flutter", r"^\s*flutter:"),
    ("Tauri", r"tauri"), ("Android", r"com\.android\.application"),
]
HINTS = [
    ("ui", r'"(react|vue|svelte|next|nuxt|astro|@angular/core|solid-js|preact)"\s*:|flutter:|react-native|streamlit|jinja|htmx'),
    ("http-api", r'express|fastify|"hono"|nestjs|fastapi|\bflask\b|django|rails|spring-boot|quarkus|gin-gonic|labstack/echo|gofiber|axum|actix-web|AspNetCore|phoenix|laravel|symfony|grpc|graphql'),
    ("database", r'prisma|sqlalchemy|typeorm|sequelize|drizzle|knex|gorm|diesel|\bsqlx\b|activerecord|\becto\b|hibernate|EntityFramework|psycopg|\bpg\b|mysql|mongo|redis|sqlite|pymongo|jdbc|doctrine|eloquent|\bpgx\b'),
    ("cli", r'"bin"\s*:|\[project\.scripts\]|spf13/cobra|\bclap\b|\bclick\b|\btyper\b|commander|yargs|oclif|urfave/cli|argparse'),
    ("published-package", r'"publishConfig"|\[tool\.poetry\]|\[project\]\s*$|"private"\s*:\s*false|crate-type|maven-publish'),
]
AGENT_MARK = re.compile(
    r"co-authored-by:.*(claude|codex|copilot|cursor|droid|gemini|devin|opencode|aider|\bamp\b|jules|openhands)"
    r"|generated with \[?(claude|codex|cursor|opencode)|assisted-by:|\[bot\]|🤖", re.I)
JUNK = re.compile(
    r"(^|/)(\.env(\.(local|dev|development|prod|production|staging|test))?|id_rsa|id_ed25519|.*\.pem|.*\.p12|.*\.pfx"
    r"|\.DS_Store|Thumbs\.db|.*\.pyc)$|(^|/)(node_modules|__pycache__|\.idea|\.venv|\.terraform)/", re.I)
TODO = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b(.*)")
TICKET = re.compile(r"#\d+|[A-Z][A-Z0-9]+-\d+|https?://")
TOOLS = ["git", "gh", "glab", "az", "docker", "podman", "node", "npm", "pnpm", "yarn", "bun", "deno", "python3",
         "uv", "poetry", "go", "cargo", "java", "mvn", "gradle", "dotnet", "ruby", "php", "just", "task", "make",
         "mise", "pre-commit", "lefthook", "wkhtmltopdf"]


def list_files(repo, ignore):
    files = None
    inside = run(["git", "-C", str(repo), "rev-parse", "--is-inside-work-tree"])
    if inside and inside.strip() == "true":
        out = run(["git", "-C", str(repo), "ls-files", "-co", "--exclude-standard", "-z"], timeout=120)
        if out is not None:
            files = [f for f in out.split("\0") if f]
    if files is None:
        files = []
        for root, dirs, names in os.walk(repo):
            dirs[:] = [d for d in dirs if d not in ignore and not os.path.islink(os.path.join(root, d))]
            for n in names:
                files.append(os.path.relpath(os.path.join(root, n), repo).replace(os.sep, "/"))
            if len(files) > MAX_FILES:
                break
    single = {i for i in ignore if "/" not in i}
    multi = ["/" + i + "/" for i in ignore if "/" in i]
    kept = []
    for f in files:
        parts = f.split("/")
        if any(p in single for p in parts[:-1]):
            continue
        if multi and any(m in "/" + f for m in multi):
            continue
        kept.append(f)
    truncated = len(kept) > MAX_FILES
    return sorted(kept)[:MAX_FILES], truncated


def git_meta(repo):
    meta = {"git": False}
    if not shutil.which("git"):
        return meta
    g = ["git", "-C", str(repo)]
    inside = run(g + ["rev-parse", "--is-inside-work-tree"])
    if not inside or inside.strip() != "true":
        return meta
    meta["git"] = True
    meta["commit"] = (run(g + ["rev-parse", "HEAD"]) or "").strip()
    meta["branch"] = (run(g + ["rev-parse", "--abbrev-ref", "HEAD"]) or "").strip()
    meta["dirty"] = bool((run(g + ["status", "--porcelain"]) or "").strip())
    remote = (run(g + ["config", "--get", "remote.origin.url"]) or "").strip()
    remote = re.sub(r"//[^/@]+@", "//", remote)
    meta["remote"] = remote
    head = (run(g + ["symbolic-ref", "--short", "refs/remotes/origin/HEAD"]) or "").strip()
    meta["default_branch"] = head.split("/", 1)[1] if "/" in head else ""
    host = ""
    m = re.search(r"(?:@|//)([^/:]+)[:/]", remote)
    if m:
        host = m.group(1).lower()
    forge, cli = "unknown", ""
    if "github" in host:
        forge, cli = "github", "gh"
    elif "gitlab" in host:
        forge, cli = "gitlab", "glab"
    elif "azure" in host or "visualstudio" in host:
        forge, cli = "azure-devops", "az"
    elif "bitbucket" in host:
        forge = "bitbucket"
    elif host:
        forge = "other"
    meta["forge"] = {"type": forge, "host": host, "cli": cli, "cli_installed": bool(cli and shutil.which(cli))}
    log = run(g + ["log", "--since=90.days", "-n", "3000", "--date=short", "--format=%an%x1f%ad%x1f%B%x1e"], timeout=60) or ""
    commits, authors, days, agent = 0, set(), set(), 0
    for rec in log.split("\x1e"):
        parts = rec.strip().split("\x1f")
        if len(parts) < 3:
            continue
        commits += 1
        authors.add(parts[0])
        days.add(parts[1])
        if AGENT_MARK.search(parts[0] + "\n" + parts[2]):
            agent += 1
    meta["activity_90d"] = {"commits": commits, "authors": len(authors), "active_days": len(days), "agent_marked_commits": agent}
    tracked = (run(g + ["ls-files", "-z"], timeout=120) or "").split("\0")
    junk = [f for f in tracked if f and JUNK.search(f)
            and not re.search(r"\.env\.(example|sample|template|dist)$", f)]
    meta["tracked_junk"] = {"count": len(junk), "sample": junk[:10]}
    return meta


def repo_name(repo, meta):
    """Name from the remote when there is one: a clone directory is often called `repo` or `src`."""
    remote = (meta.get("remote") or "").rstrip("/")
    name = re.sub(r"\.git$", "", remote.rsplit("/", 1)[-1].rsplit(":", 1)[-1]) if remote else ""
    return name or repo.name


def discover_apps(repo, files, config):
    if config.get("apps"):
        apps = []
        for a in config["apps"]:
            a = dict(a)
            a.setdefault("name", a["path"].rstrip("/").split("/")[-1] or Path(repo).resolve().name)
            a.setdefault("kind", "app")
            a.setdefault("scored", True)
            a["reason"] = "declared in the configuration"
            apps.append(a)
        return apps, True
    by_dir = {}
    for f in files:
        d, _, name = f.rpartition("/")
        eco = MANIFESTS.get(name) or MANIFEST_SUFFIX.get(os.path.splitext(name)[1])
        if eco and eco != "terraform":
            by_dir.setdefault(d, set()).add(eco)
    cands = []
    for d in sorted(by_dir):
        if not d:
            continue
        parts = d.split("/")
        if len(parts) > 4 or any(p.lower() in NOT_AN_APP for p in parts):
            continue
        if any(d.startswith(c + "/") for c in cands):
            continue
        cands.append(d)
    fileset = set(files)
    root_name = Path(repo).resolve().name
    if not cands:
        return [{"path": ".", "name": root_name, "kind": "app", "scored": True,
                 "ecosystems": sorted(by_dir.get("", [])), "reason": "single unit at the repository root"}], False
    apps = []
    for d in cands:
        first = d.split("/")[0].lower()
        reason, kind = "", "unknown"
        text = "".join(read_text(repo, d + "/" + n) for n in MANIFESTS if d + "/" + n in fileset)
        if any((d + "/" + n) in fileset for n in ("Dockerfile", "main.go", "manage.py", "Procfile", "fly.toml", "vercel.json", "wrangler.toml")):
            kind, reason = "app", "has an entry point or deployment file"
        elif first in APP_DIRS:
            kind, reason = "app", "under %s/" % first
        elif re.search(r'"(start|dev|serve)"\s*:', text):
            kind, reason = "app", "has a start or dev script"
        elif first in LIB_DIRS:
            kind, reason = "lib", "under %s/" % first
        apps.append({"path": d, "name": d.split("/")[-1], "kind": kind, "scored": kind != "lib",
                     "ecosystems": sorted(by_dir[d]), "reason": reason or "has a package manifest"})
    if "" in by_dir and sum(1 for a in apps if a["kind"] == "app") < 2:
        # A root manifest with fewer than two sub-apps: one product whose helpers carry their own manifest.
        return [{"path": ".", "name": root_name, "kind": "app", "scored": True, "ecosystems": sorted(by_dir[""]),
                 "reason": "manifest at the repository root; nested manifests (%s) treated as parts of it"
                           % ", ".join(a["path"] for a in apps)}], False
    if not any(a["scored"] for a in apps):
        for a in apps:
            a["scored"] = True
    return apps, True


def app_of(path, app_paths):
    best = "."
    for p in app_paths:
        if p != "." and (path == p or path.startswith(p + "/")) and len(p) > len(best):
            best = p
    return best


def detect_stack(repo, files, apps):
    app_paths = [a["path"] for a in apps]
    langs = {p: {} for p in app_paths + ["."]}
    manifests = {p: [] for p in app_paths + ["."]}
    for f in files:
        owner = app_of(f, app_paths)
        name = f.rsplit("/", 1)[-1]
        ext = os.path.splitext(name)[1].lower()
        lang = LANG_EXT.get(ext)
        if lang:
            langs[owner][lang] = langs[owner].get(lang, 0) + 1
        if name in MANIFESTS or ext in (".csproj", ".fsproj"):
            manifests[owner].append(f)
    for a in apps:
        p = a["path"]
        own = manifests.get(p, [])[:12]
        text = "\n".join(read_text(repo, m) for m in own)
        counts = dict(langs.get(p, {}))
        if p != "." and not counts:
            counts = {}
        a["manifests"] = own[:6]
        a["languages"] = [k for k, _ in sorted(counts.items(), key=lambda kv: -kv[1])[:3]]
        a["frameworks"] = [n for n, rx in FRAMEWORKS if re.search(rx, text, re.I | re.M)]
        a["hints"] = [n for n, rx in HINTS if re.search(rx, text, re.I | re.M)]
    total = {}
    for d in langs.values():
        for k, v in d.items():
            total[k] = total.get(k, 0) + v
    return {"languages": [k for k, _ in sorted(total.items(), key=lambda kv: -kv[1])[:6]],
            "root_manifests": manifests.get(".", [])[:8]}


def eval_signals(repo, files, sigdefs, apps):
    app_paths = [a["path"] for a in apps]
    hits = {name: [] for name in sigdefs["signals"]}
    counts = {name: {} for name in sigdefs["signals"]}

    def add(name, hit):
        owner = app_of(hit["path"], app_paths)
        c = counts[name]
        c[owner] = c.get(owner, 0) + 1
        if c[owner] <= 4 and len(hits[name]) < 16:
            hits[name].append(hit)

    for name, d in sigdefs["signals"].items():
        rx = compile_globs(d.get("paths"))
        if rx:
            for f in files:
                if rx.search(f):
                    add(name, {"path": f})
    rules = {}
    for name, d in sigdefs["signals"].items():
        for rule in d.get("content", []):
            try:
                rx = re.compile(rule["re"], re.I | re.M)
            except re.error as exc:
                die("signal %s: bad regex: %s" % (name, exc))
            for g in rule["in"]:
                rules.setdefault(g, []).append((name, rx))
    todo = {"total": 0, "with_ticket": 0, "sample": []}
    truncated = []
    for g, grules in rules.items():
        grx = compile_globs(sigdefs["groups"].get(g))
        if not grx:
            continue
        gfiles = [f for f in files if grx.search(f)]
        cap = GROUP_CAP.get(g, DEFAULT_GROUP_CAP)
        if len(gfiles) > cap:
            step = len(gfiles) / float(cap)
            gfiles = [gfiles[int(i * step)] for i in range(cap)]
            truncated.append(g)
        for f in gfiles:
            text = read_text(repo, f)
            if not text:
                continue
            for name, rx in grules:
                n = 0
                for m in rx.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    start = text.rfind("\n", 0, m.start()) + 1
                    end = text.find("\n", m.end())
                    snippet = text[start:end if end != -1 else len(text)].strip()[:160]
                    add(name, {"path": f, "line": line, "text": snippet})
                    n += 1
                    if n >= 2:
                        break
            if g == "code":
                for m in TODO.finditer(text):
                    todo["total"] += 1
                    if TICKET.search(m.group(2)[:80]):
                        todo["with_ticket"] += 1
                    elif len(todo["sample"]) < 5:
                        todo["sample"].append("%s:%d" % (f, text.count("\n", 0, m.start()) + 1))
    out = {}
    for name in sigdefs["signals"]:
        out[name] = {"count": sum(counts[name].values()), "by_app": counts[name], "hits": hits[name]}
    return out, todo, truncated


def instruction_files(repo, files, apps):
    app_paths = [a["path"] for a in apps]
    rx = re.compile(r"(^|/)(AGENTS|CLAUDE|GEMINI|AGENT)\.md$|(^|/)\.github/copilot-instructions\.md$|(^|/)\.cursorrules$", re.I)
    out = []
    for f in files:
        if not rx.search(f):
            continue
        text = read_text(repo, f)
        lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
        body = text.strip()
        out.append({"path": f, "lines": lines, "root": "/" not in f or f.startswith(".github/"),
                    "app": app_of(f, app_paths),
                    "imports_only": bool(re.fullmatch(r"(@\S+\s*)+", body)) if body else False,
                    "empty": len(body) < 40})
    return out[:40]


def hints_for(criterion, signals, computed, app=None, multi=False):
    out = []
    for s in criterion.get("signals", []):
        if s in signals:
            sig = signals[s]
            if multi and app is not None:
                own = sig["by_app"].get(app, 0)
                root = sig["by_app"].get(".", 0) if app != "." else 0
                paths = [h for h in sig["hits"] if app_of_hit(h, app)]
                label = "%s: %d in app, %d at root" % (s, own, root)
            else:
                paths = sig["hits"]
                label = "%s: %d hit(s)" % (s, sig["count"])
            if paths:
                label += " — " + "; ".join(fmt_hit(h) for h in paths[:4])
            out.append(label)
        elif s in computed:
            out.append("%s: %s" % (s, json.dumps(computed[s], ensure_ascii=False)[:300]))
    return out


def app_of_hit(hit, app):
    p = hit["path"]
    return app == "." or p == app or p.startswith(app + "/")


def fmt_hit(h):
    return h["path"] + (":%d" % h["line"] if "line" in h else "")


def cmd_collect(args):
    repo = Path(args.repo).resolve()
    if not repo.is_dir():
        die("not a directory: %s" % repo)
    out = Path(args.out).resolve()
    config = load_config(repo, args.config)
    model, crits = load_catalogue(config)
    sigdefs = load_signals(config)
    ignore = set(sigdefs["ignore_dirs"]) | set(config.get("exclude_dirs", []))
    try:
        ignore.add(str(out.relative_to(repo)).split(os.sep)[0])
    except ValueError:
        pass
    files, truncated = list_files(repo, ignore)
    excl = compile_globs(config.get("exclude"))
    if excl:
        files = [f for f in files if not excl.search(f)]
    meta = git_meta(repo)
    if config.get("apps"):
        # Declared units: files of undeclared sibling units are out of scope, not root-level evidence.
        declared = [a["path"].strip("/") for a in config["apps"] if a.get("path") not in (None, "", ".")]
        parents = {d.rsplit("/", 1)[0] + "/" for d in declared if "/" in d}
        def in_scope(f):
            for par in parents:
                if f.startswith(par) and "/" in f[len(par):]:
                    return any(f.startswith(d + "/") for d in declared)
            return True
        files = [f for f in files if in_scope(f)]
    apps, monorepo = discover_apps(repo, files, config)
    for a in apps:
        if a["path"] == ".":
            a["name"] = repo_name(repo, meta)
    stack = detect_stack(repo, files, apps)
    signals, todo, trunc_groups = eval_signals(repo, files, sigdefs, apps)
    instr = instruction_files(repo, files, apps)
    forge = meta.get("forge", {})
    computed = {
        "manifest": {a["path"]: a.get("manifests", []) for a in apps},
        "tracked_junk": meta.get("tracked_junk", {}),
        "git_activity": meta.get("activity_90d", {}),
        "git_agent_commits": {"agent_marked_commits_90d": meta.get("activity_90d", {}).get("agent_marked_commits", 0),
                              "commits_90d": meta.get("activity_90d", {}).get("commits", 0)},
        "forge_cli": forge,
        "todo_count": todo,
        "agent_instructions_nested": [i["path"] for i in instr if not i["root"]],
        "instruction_files": instr,
    }
    evidence = {
        "schema": "agent-readiness/evidence@1", "skill_version": VERSION,
        "generated": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "repo": dict({"name": repo_name(repo, meta), "path": str(repo)}, **{k: v for k, v in meta.items() if k not in ("tracked_junk",)}),
        "files": {"count": len(files), "truncated": truncated, "content_groups_sampled": trunc_groups},
        "monorepo": monorepo, "apps": apps, "stack": stack,
        "tools": {t: bool(shutil.which(t)) for t in TOOLS},
        "signals": signals, "computed": computed,
        "config": {k: config[k] for k in config if k not in ("criteria", "signals")},
    }
    write_json(out / "evidence.json", evidence)

    wanted = set(args.pillars.split(",")) if args.pillars else None
    scored = [a for a in apps if a.get("scored", True)]
    multi = len(scored) > 1
    findings = {}
    overrides = config.get("overrides", {})
    for c in crits:
        if wanted and c["pillar"] not in wanted:
            continue
        entry = {"level": c["level"], "pillar": c["pillar"], "scope": c["scope"], "needs": c["needs"],
                 "origin": c["origin"], "question": tr(c.get("question") or c.get("title"), "en"),
                 "pass_when": c.get("pass", "")}
        if c.get("na"):
            entry["na_when"] = c["na"]
        if c["id"] in overrides:
            entry.update({"status": overrides[c["id"]].get("status"), "evidence": CONFIG_NAME,
                          "rationale": overrides[c["id"]].get("rationale") or overrides[c["id"]].get("reason", ""),
                          "overridden": True})
        elif c["scope"] == "app" and multi:
            entry["apps"] = {a["path"]: {"status": None, "evidence": "", "rationale": "",
                                         "hints": hints_for(c, signals, computed, a["path"], True)} for a in scored}
            entry["fix"] = ""
        else:
            entry.update({"hints": hints_for(c, signals, computed), "status": None, "evidence": "", "rationale": "", "fix": ""})
        findings[c["id"]] = entry
    template = {
        "schema": "agent-readiness/findings@1",
        "howto": "Set status to pass, partial, fail, na or unknown for every criterion (per app where an `apps` map is present). "
                 "pass/partial/fail need `evidence` (file:line, command and its result, or URL) and a one-sentence `rationale`. "
                 "na and unknown need a `rationale`. For fail and partial, fill `fix`: one sentence, in the report language, saying what to change "
                 "in this repository (it replaces the generic hint in the action plan). Hints are leads to check, not verdicts. "
                 "Write evidence, rationale and fix in the report language. Extra keys are ignored.",
        "repo": evidence["repo"], "generated": evidence["generated"],
        "access": ["files"], "assessor": {"agent": "", "model": ""},
        "apps": [{k: a.get(k) for k in ("path", "name", "kind", "scored", "languages", "frameworks", "hints")} for a in apps],
        "findings": findings,
    }
    fpath = out / "findings.json"
    if fpath.exists() and not args.force:
        fpath = out / "findings.template.json"
    write_json(fpath, template)

    print("repository : %s  (%s files%s)" % (repo.name, len(files), ", truncated" if truncated else ""))
    if meta.get("git"):
        print("git        : %s @ %s%s  forge=%s" % (meta.get("branch"), meta.get("commit", "")[:10],
              " (uncommitted changes)" if meta.get("dirty") else "", forge.get("type")))
    print("languages  : %s" % (", ".join(stack["languages"]) or "none detected"))
    print("units      : %d (%s)" % (len(apps), "monorepo" if monorepo else "single"))
    for a in apps[:30]:
        print("  - %-32s %-7s %s  [%s] %s" % (a["path"], a["kind"], "scored " if a.get("scored") else "skipped",
              ", ".join(a.get("frameworks") or a.get("languages") or a.get("ecosystems", [])), a.get("reason", "")))
    no_hit = [c["id"] for c in crits if c.get("signals") and c["id"] in findings
              and not any(signals.get(s, {}).get("count") for s in c["signals"] if s in signals)
              and any(s in signals for s in c["signals"])]
    print("criteria   : %d to assess; %d have no file signal at all (likely gaps, still to confirm)" % (len(findings), len(no_hit)))
    print("no signal  : %s" % (", ".join(no_hit) or "-"))
    print("wrote      : %s" % (out / "evidence.json"))
    print("wrote      : %s  <- fill this in, then run `validate` and `score`" % fpath)


# ----------------------------------------------------------------- validate

def normalise_findings(data, crits, apps):
    """Return {criterion id: {'status','evidence','rationale'} or {'apps': {path: {...}}}} and a list of problems."""
    problems, out = [], {}
    raw = data.get("findings", {})
    scored = [a["path"] for a in apps if a.get("scored", True)]
    multi = len(scored) > 1

    def check(where, f):
        st = f.get("status")
        if st not in STATUSES:
            problems.append("%s: status is %r, expected one of %s" % (where, st, ", ".join(STATUSES)))
            return
        if not (f.get("rationale") or "").strip():
            problems.append("%s: rationale is empty" % where)
        if st in ("pass", "partial", "fail") and not (f.get("evidence") or "").strip():
            problems.append("%s: %s needs evidence (file:line, command result or URL)" % (where, st))

    for c in crits:
        f = raw.get(c["id"])
        if f is None:
            continue
        if c["scope"] == "app" and multi and isinstance(f.get("apps"), dict) and f.get("status") is None:
            per = {}
            for p in scored:
                if p not in f["apps"]:
                    problems.append("%s: no entry for app %s" % (c["id"], p))
                    continue
                check("%s[%s]" % (c["id"], p), f["apps"][p])
                per[p] = {k: f["apps"][p].get(k, "") for k in ("status", "evidence", "rationale")}
            out[c["id"]] = {"apps": per, "fix": (f.get("fix") or "").strip(), "effort": f.get("effort"), "mode": f.get("mode")}
        else:
            check(c["id"], f)
            base = {k: f.get(k, "") for k in ("status", "evidence", "rationale")}
            base["fix"] = (f.get("fix") or "").strip()
            base["effort"], base["mode"] = f.get("effort"), f.get("mode")
            if f.get("overridden"):
                base["overridden"] = True
            out[c["id"]] = base
    known = {c["id"] for c in crits}
    for k in raw:
        if k not in known:
            problems.append("%s: unknown criterion id (typo, or disabled in config)" % k)
    return out, problems


def cmd_validate(args):
    data = load_json(args.findings)
    repo = args.repo or data.get("repo", {}).get("path") or "."
    config = load_config(repo, args.config)
    _, crits = load_catalogue(config)
    _, problems = normalise_findings(data, crits, data.get("apps", []))
    missing = [c["id"] for c in crits if c["id"] not in data.get("findings", {})]
    if missing:
        print("note: %d criteria are absent from the findings and will be left out: %s" % (len(missing), ", ".join(missing[:12]) + (" …" if len(missing) > 12 else "")))
    if problems:
        print("%d problem(s):" % len(problems))
        for p in problems:
            print("  - " + p)
        sys.exit(1)
    print("findings are valid (%d criteria)" % len(data.get("findings", {})))


# -------------------------------------------------------------------- score

def pts(status, points):
    return points.get(status)


def aggregate(c, f, scored_apps, points, unknown_fail):
    """Return dict(status, points, max, numerator, denominator, unverified, per_app)."""
    if "apps" in f:
        per, total, n, npass, napp, unver = {}, 0.0, 0, 0, 0, 0
        for p in scored_apps:
            a = f["apps"].get(p)
            if not a:
                continue
            st = a["status"]
            per[p] = a
            if st == "na":
                continue
            napp += 1
            if st == "unknown":
                unver += 1
                if unknown_fail:
                    n += 1
                continue
            total += points[st]
            n += 1
            if st == "pass":
                npass += 1
        if napp == 0:
            return dict(status="na", points=0.0, max=0.0, numerator=0, denominator=0, unverified=0.0, per_app=per)
        if n == 0:
            return dict(status="unknown", points=0.0, max=0.0, numerator=0, denominator=napp, unverified=2.0, per_app=per)
        mean = total / n
        status = "pass" if mean >= 2 else "fail" if mean <= 0 else "partial"
        return dict(status=status, points=mean, max=2.0, numerator=npass, denominator=napp,
                    unverified=2.0 * unver / napp, per_app=per)
    st = f["status"]
    if st == "na":
        return dict(status="na", points=0.0, max=0.0, numerator=0, denominator=0, unverified=0.0, per_app={})
    if st == "unknown":
        return dict(status="unknown", points=0.0, max=2.0 if unknown_fail else 0.0, numerator=0, denominator=1,
                    unverified=2.0, per_app={})
    return dict(status=st, points=float(points[st]), max=2.0, numerator=1 if st == "pass" else 0, denominator=1,
                unverified=0.0, per_app={})


def level_table(rows, threshold):
    """rows: list of (level, points, max, unverified). Return per-level stats and achieved level."""
    levels, achieved, open_ = [], 0, True
    for lv in range(1, 6):
        sel = [r for r in rows if r[0] == lv]
        p = sum(r[1] for r in sel)
        m = sum(r[2] for r in sel)
        u = sum(r[3] for r in sel)
        rate = (p / m) if m > 0 else None
        if rate is None:
            reached = (u == 0)
        else:
            reached = rate + 1e-9 >= threshold
        provisional = (u / (m + u)) > 0.2 if (m + u) > 0 else False
        if open_ and reached:
            achieved = lv
        else:
            open_ = False
        levels.append({"level": lv, "points": round(p, 2), "max": round(m, 2), "rate": None if rate is None else round(rate, 4),
                       "reached": bool(reached), "criteria": len(sel), "unverified_points": round(u, 2),
                       "provisional": bool(provisional)})
    return levels, achieved


def rules_fingerprint(crits, threshold, points):
    """Changes when a rule that can move a score changes: catalogue, team overrides, threshold, points."""
    rows = [[c.get(k) for k in ("id", "level", "pillar", "scope", "origin", "pass", "na_when")] for c in crits]
    blob = json.dumps([rows, threshold, points], sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:12]


def read_history(path):
    rows = []
    p = Path(path)
    if not p.is_file():
        return rows
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and "level" in row:
            rows.append(row)
    return rows


def history_entry(out):
    return {"schema": "agent-readiness/history@1", "generated": out["generated"], "commit": out["repo"].get("commit"),
            "branch": out["repo"].get("branch"), "dirty": bool(out["repo"].get("dirty")), "skill_version": out["skill_version"], "rules": out.get("rules"),
            "profile": out["profile"], "threshold": out["threshold"], "unknown_policy": out["unknown_policy"],
            "pillars_filter": out["pillars_filter"], "access": out["access"], "assessor": out.get("assessor"),
            "level": out["level"]["achieved"], "rate": out["totals"]["rate"],
            "levels": [l["rate"] for l in out["levels"]], "pillars": {q["id"]: q["rate"] for q in out["pillars"]},
            "counts": {k: out["totals"][k] for k in STATUSES},
            "criteria": {r["id"]: [r["status"], r["points"], r["max"]] for r in out["criteria"]}}


def comparable(a, b):
    """Two assessments compare only when they count the same things the same way."""
    return all(a.get(k) == b.get(k) for k in ("profile", "pillars_filter", "unknown_policy"))


def same_state(a, b):
    """A second score of the same repository state corrects the entry instead of adding one."""
    if not comparable(a, b) or a.get("rules") != b.get("rules") or a.get("commit") != b.get("commit"):
        return False
    if a.get("commit") and not a.get("dirty") and not b.get("dirty"):
        return True
    return (a.get("generated") or "")[:10] == (b.get("generated") or "")[:10]


def diff_previous(before, meta, out):
    """before: {criterion id: (points, max)}; meta: level, rate, pillar rates of the earlier assessment."""
    res = out["criteria"]
    improved = [r["id"] for r in res if r["id"] in before and r["max"] > 0 and before[r["id"]][1] > 0 and r["points"] > before[r["id"]][0]]
    regressed = [r["id"] for r in res if r["id"] in before and r["max"] > 0 and before[r["id"]][1] > 0 and r["points"] < before[r["id"]][0]]
    moved = []
    for q in out["pillars"]:
        b = (meta.get("pillars") or {}).get(q["id"])
        if b is not None and q["rate"] is not None and abs(q["rate"] - b) >= 0.005:
            moved.append({"id": q["id"], "name": q["name"], "before": b, "after": q["rate"]})
    return {"generated": meta.get("generated"), "commit": meta.get("commit"), "level": meta.get("level"), "rate": meta.get("rate"),
            "skill_version": meta.get("skill_version"),
            "rules_changed": (meta["rules"] != out["rules"]) if meta.get("rules") else
                             bool(meta.get("skill_version")) and meta.get("skill_version") != out["skill_version"],
            "improved": improved, "regressed": regressed, "added": [r["id"] for r in res if r["id"] not in before], "pillars": moved}


def cmd_score(args):
    data = load_json(args.findings)
    repo_meta = data.get("repo", {})
    repo = args.repo or repo_meta.get("path") or "."
    config = load_config(repo, args.config)
    model, crits = load_catalogue(config)
    profile = args.profile or config.get("profile") or "atlas"
    if profile not in model["profiles"]:
        die("unknown profile %r (available: %s)" % (profile, ", ".join(model["profiles"])))
    counted_origins = set(model["profiles"][profile]["counted"])
    if config.get("count_custom"):
        counted_origins.add("custom")
    wanted = set((args.pillars or ",".join(config.get("pillars", []))).split(",")) - {""}
    threshold = float(config.get("threshold", model["threshold"]))
    unknown_fail = (args.unknown or config.get("unknown", "exclude")) == "fail"
    lang = args.lang or config.get("lang") or "en"
    apps = data.get("apps", [])
    scored_apps = [a["path"] for a in apps if a.get("scored", True)]
    findings, problems = normalise_findings(data, crits, apps)
    if problems and not args.lenient:
        print("findings are not valid; run `validate` and fix:", file=sys.stderr)
        for p in problems[:20]:
            print("  - " + p, file=sys.stderr)
        sys.exit(1)
    points = model["points"]
    rows, core_rows, results = [], [], []
    app_rows = {p: [] for p in scored_apps}
    for c in crits:
        if wanted and c["pillar"] not in wanted:
            continue
        f = findings.get(c["id"])
        if not f or ("apps" not in f and f.get("status") not in STATUSES):
            continue
        agg = aggregate(c, f, scored_apps, points, unknown_fail)
        counted = c["origin"] in counted_origins
        row = (c["level"], agg["points"], agg["max"], agg["unverified"])
        if counted:
            rows.append(row)
        if c["origin"] == "atlas":
            core_rows.append(row)
        if counted and len(scored_apps) > 1:
            for p in scored_apps:
                if "apps" in f:
                    a = f["apps"].get(p)
                    if not a or a["status"] == "na":
                        continue
                    if a["status"] == "unknown":
                        app_rows[p].append((c["level"], 0.0, 2.0 if unknown_fail else 0.0, 2.0))
                    else:
                        app_rows[p].append((c["level"], float(points[a["status"]]), 2.0, 0.0))
                else:
                    app_rows[p].append(row)
        fix = c.get("fix", {})
        results.append({
            "id": c["id"], "pillar": c["pillar"], "level": c["level"], "origin": c["origin"], "scope": c["scope"],
            "needs": c["needs"], "counted": counted,
            "title": tr(c.get("title"), lang), "question": tr(c.get("question") or c.get("title"), lang),
            "pass_when": c.get("pass", ""),
            "status": agg["status"], "points": round(agg["points"], 2), "max": agg["max"],
            "numerator": agg["numerator"], "denominator": agg["denominator"],
            "evidence": f.get("evidence", ""), "rationale": f.get("rationale", ""),
            "overridden": bool(f.get("overridden")),
            "apps": agg["per_app"],
            "fix": {"effort": f.get("effort") if f.get("effort") in ("S", "M", "L") else fix.get("effort", "M"),
                    "mode": f.get("mode") if f.get("mode") in ("auto", "guided", "human") else fix.get("mode", "guided"),
                    "hint": f.get("fix") or fix.get("hint", ""), "generic_hint": fix.get("hint", "")},
        })
    if not results:
        die("no assessed criterion found in the findings")
    levels, achieved = level_table(rows, threshold)
    _, core_level = level_table(core_rows, threshold)
    lvl_names = {l["level"]: l for l in model["levels"]}
    for l in levels:
        l["name"] = tr(lvl_names[l["level"]]["name"], lang)

    def rate_of(sel):
        m = sum(r["max"] for r in sel)
        return round(sum(r["points"] for r in sel) / m, 4) if m else None

    def counts_of(sel):
        return {s: sum(1 for r in sel if r["status"] == s) for s in STATUSES}

    counted_res = [r for r in results if r["counted"]]
    pillars = []
    for p in model["pillars"]:
        sel = [r for r in counted_res if r["pillar"] == p["id"]]
        allp = [r for r in results if r["pillar"] == p["id"]]
        if not allp:
            continue
        pillars.append({"id": p["id"], "name": tr(p["name"], lang), "rate": rate_of(sel), "counts": counts_of(sel),
                        "criteria": len(sel), "extra_rate": rate_of([r for r in allp if not r["counted"]]),
                        "extra_criteria": len(allp) - len(sel)})
    app_out = []
    for a in apps:
        entry = {k: a.get(k) for k in ("path", "name", "kind", "scored", "languages", "frameworks")}
        if a.get("scored", True) and len(scored_apps) > 1:
            alv, aach = level_table(app_rows[a["path"]], threshold)
            m = sum(r[2] for r in app_rows[a["path"]])
            entry["level"] = aach
            entry["level_name"] = tr(lvl_names[aach]["name"], lang)
            entry["rate"] = round(sum(r[1] for r in app_rows[a["path"]]) / m, 4) if m else None
        app_out.append(entry)

    target = args.target or config.get("target_level") or min(achieved + 1, 5)
    target = max(1, min(5, int(target)))
    gaps = [r for r in results if r["status"] in ("fail", "partial")]
    gaps.sort(key=lambda r: (r["level"], 0 if r["counted"] else 1, EFFORT_ORDER.get(r["fix"]["effort"], 1), r["points"]))
    nxt = min(achieved + 1, 5)
    actions = []
    for i, r in enumerate(gaps, 1):
        actions.append({"rank": i, "id": r["id"], "title": r["title"], "pillar": r["pillar"], "level": r["level"],
                        "status": r["status"], "counted": r["counted"], "effort": r["fix"]["effort"],
                        "mode": r["fix"]["mode"], "hint": r["fix"]["hint"], "gain": round(r["max"] - r["points"], 2),
                        "blocks_next_level": bool(r["counted"] and r["level"] == nxt and achieved < 5),
                        "within_target": r["level"] <= target})
    path = []
    for lv in range(achieved + 1, target + 1):
        st = levels[lv - 1]
        need = max(0.0, threshold * st["max"] - st["points"])
        pool = [a for a in actions if a["level"] == lv and a["counted"]]
        pool.sort(key=lambda a: (EFFORT_ORDER.get(a["effort"], 1), -a["gain"]))
        chosen, got = [], 0.0
        for a in pool:
            if got + 1e-9 >= need:
                break
            chosen.append(a["id"])
            got += a["gain"]
        path.append({"level": lv, "name": st["name"], "rate": st["rate"], "missing_points": round(need, 2),
                     "reachable": got + 1e-9 >= need, "minimal_set": chosen,
                     "to_verify": [r["id"] for r in counted_res if r["level"] == lv and r["status"] == "unknown"]})
    unknown = [{"id": r["id"], "title": r["title"], "level": r["level"], "pillar": r["pillar"], "needs": r["needs"],
                "rationale": r["rationale"], "counted": r["counted"]} for r in results if r["status"] == "unknown"]
    out = {
        "schema": "agent-readiness/results@1", "skill_version": VERSION, "rules": rules_fingerprint(crits, threshold, points),
        "generated": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "lang": lang, "profile": profile, "threshold": threshold,
        "unknown_policy": "fail" if unknown_fail else "exclude",
        "pillars_filter": sorted(wanted), "access": data.get("access", ["files"]),
        "assessor": {k: str(v).strip() for k, v in (data.get("assessor") or {}).items() if k in ("agent", "model") and str(v or "").strip()} or None,
        "repo": {k: repo_meta.get(k) for k in ("name", "remote", "commit", "branch", "dirty", "default_branch")},
        "level": {"achieved": achieved, "name": tr(lvl_names[achieved]["name"], lang),
                  "summary": tr(lvl_names[achieved]["summary"], lang) if achieved or levels[0]["rate"] is None
                  else T.get(lang, T["en"])["level0"].format(rate=round(levels[0]["rate"] * 100), thr=round(threshold * 100)),
                  "provisional": any(l["provisional"] for l in levels[:max(achieved, 1)]),
                  "atlas_core": core_level, "target": target},
        "totals": dict(counts_of(counted_res), criteria=len(counted_res), rate=rate_of(counted_res),
                       extra_criteria=len(results) - len(counted_res),
                       extra_rate=rate_of([r for r in results if not r["counted"]])),
        "levels": levels, "pillars": pillars, "apps": app_out, "path": path, "actions": actions,
        "unknown": unknown, "criteria": results,
        "model": {"levels": [{"level": l["level"], "name": tr(l["name"], lang), "summary": tr(l["summary"], lang)} for l in model["levels"]],
                  "statuses": {k: tr(v, lang) for k, v in model["statuses"].items()},
                  "effort": model["effort"], "fix_modes": model["fix_modes"], "source": model["source"]},
    }
    dest = Path(args.out)
    target_file = dest if dest.suffix == ".json" else dest / "results.json"
    if args.previous and Path(args.previous).is_file():
        prev = load_json(args.previous)
        out["previous"] = diff_previous(
            {r["id"]: (r.get("points", 0), r.get("max", 0)) for r in prev.get("criteria", [])},
            {"generated": prev.get("generated"), "commit": prev.get("repo", {}).get("commit"),
             "level": prev.get("level", {}).get("achieved"), "rate": prev.get("totals", {}).get("rate"),
             "skill_version": prev.get("skill_version"), "rules": prev.get("rules"), "pillars": {q["id"]: q.get("rate") for q in prev.get("pillars", [])}}, out)
    if not args.no_history:
        hist_file = Path(args.history) if args.history else target_file.parent / HISTORY_NAME
        rows = read_history(hist_file)
        entry = history_entry(out)
        if rows and same_state(rows[-1], entry):
            rows.pop()
        earlier = [h for h in rows if comparable(h, entry)]
        if earlier and "previous" not in out:
            last = earlier[-1]
            out["previous"] = diff_previous({k: (v[1], v[2]) for k, v in (last.get("criteria") or {}).items()}, last, out)
        rows.append(entry)
        out["history"] = [{k: h.get(k) for k in ("generated", "commit", "level", "rate", "skill_version")}
                          for h in earlier + [entry]][-HISTORY_SHOWN:]
        hist_file.parent.mkdir(parents=True, exist_ok=True)
        hist_file.write_text("".join(json.dumps(h, ensure_ascii=False, separators=(",", ":")) + "\n" for h in rows), encoding="utf-8")
    write_json(target_file, out)
    t = out["totals"]
    print("level %d — %s%s   (%s profile, %s%% of points, %d criteria)" % (
        achieved, out["level"]["name"], " (provisional)" if out["level"]["provisional"] else "", profile,
        "n/a" if t["rate"] is None else round(t["rate"] * 100), t["criteria"]))
    for l in levels:
        print("  L%d %-22s %5s  %s%s" % (l["level"], l["name"], "n/a" if l["rate"] is None else "%d%%" % round(l["rate"] * 100),
              "reached" if l["reached"] else "not reached", "  (provisional: many unverified)" if l["provisional"] else ""))
    if profile != "atlas":
        print("atlas core level: %d" % core_level)
    print("pass %(pass)d  partial %(partial)d  fail %(fail)d  n/a %(na)d  not verified %(unknown)d" % t)
    print("wrote %s" % target_file)
    if out.get("previous"):
        pv = out["previous"]
        print("since %s: level %s -> %d, rate %s -> %s, improved %d, regressed %d%s" % (
            (pv.get("generated") or "?")[:10], pv.get("level"), achieved,
            "n/a" if pv.get("rate") is None else "%d%%" % round(pv["rate"] * 100),
            "n/a" if t["rate"] is None else "%d%%" % round(t["rate"] * 100), len(pv["improved"]), len(pv["regressed"]),
            "  (the rules changed in between)" if pv.get("rules_changed") else ""))
    if args.fail_under is not None and achieved < args.fail_under:
        print("level %d is under the required level %d" % (achieved, args.fail_under), file=sys.stderr)
        sys.exit(3)
    if out.get("previous", {}).get("regressed") and args.fail_on_regression:
        print("regressed: %s" % ", ".join(out["previous"]["regressed"]), file=sys.stderr)
        sys.exit(3)


# ------------------------------------------------------------------- render

NEEDS_ACCESS = {"team": "interview"}

T = {
    "en": {
        "title": "Agent readiness", "level": "Level", "of_points": "of points", "profile": "profile", "commit": "commit",
        "provisional": "provisional: too many criteria at this level are not verified",
        "summary": "Summary", "levels": "Levels", "rate": "Rate", "threshold": "Threshold", "reached": "Reached",
        "yes": "yes", "no": "no", "criteria": "Criteria", "pillars": "Pillars", "pillar": "Pillar",
        "apps": "Applications", "app": "Application", "kind": "Kind", "stack": "Stack",
        "path_title": "What it takes to reach the next level", "missing": "Points missing", "minimal": "Shortest set of actions",
        "to_verify": "Still to verify", "plan": "Action plan", "action": "Action", "effort": "Effort", "mode": "Who",
        "how": "How", "blocks": "blocks next level", "detail": "Criteria in detail", "criterion": "Criterion",
        "status": "Status", "evidence": "Evidence", "rationale": "Rationale", "extensions": "Extension and custom criteria (not counted in the level)",
        "unknown": "Not verified", "needs": "Needs", "method": "Method", "none": "None.", "counted": "counted",
        "not_counted": "not counted", "before": "Since the previous assessment", "trend": "Trend", "trend_title": "Share of points at each assessment",
        "date": "Date", "version": "Rules", "pillar_moves": "Pillars that moved", "assessor": "Assessed by",
        "rules_changed": "The rules changed between the two assessments. Part of the difference comes from the rules, not from the repository.",
        "pf_trend": "Since the previous one", "pf_stale": "older than {n} days", "pf_history": "Earlier portfolios", "pf_rate": "Mean rate", "improved": "Improved", "regressed": "Regressed",
        "atlas_core": "Atlas core level", "access": "Access", "all": "All", "filter": "Filter", "search": "Search…",
        "per_app": "Per application", "generated": "generated", "overridden": "set by repository config",
        "method_text": "Each criterion is scored pass (2), partial (1) or fail (0). Not applicable and not verified criteria are left out of the calculation. "
                       "A level is reached when its criteria obtain at least {thr}% of their points and every lower level is reached. "
                       "The model is the Atlas AI SDLC scale (sdlc.edebost.com, CC BY 4.0). It is a proposal, not a standard. "
                       "Statuses were judged by a coding agent from collected evidence: check the evidence before acting on a status.",
        "mode_auto": "agent alone", "mode_guided": "agent with your input", "mode_human": "team decision",
        "top_actions": "First actions", "level_reached_max": "Highest level reached.",
        "level0": "Level 1 is not reached: {rate}% of its points, for a threshold of {thr}%.",
        "colon": ":", "pf_title": "portfolio", "pf_repos": "repositories", "pf_repo1": "repository", "pf_repo": "Repository", "pf_mean": "mean level, rounded down",
        "pf_weakest": "Weakest pillar", "pf_blockers": "Blockers", "pf_common": "Criteria that block the most repositories",
    },
    "fr": {
        "title": "Préparation aux agents", "level": "Niveau", "of_points": "des points", "profile": "profil", "commit": "commit",
        "provisional": "provisoire : trop de critères de ce niveau ne sont pas vérifiés",
        "summary": "Synthèse", "levels": "Niveaux", "rate": "Taux", "threshold": "Seuil", "reached": "Atteint",
        "yes": "oui", "no": "non", "criteria": "Critères", "pillars": "Piliers", "pillar": "Pilier",
        "apps": "Applications", "app": "Application", "kind": "Type", "stack": "Stack",
        "path_title": "Ce qu’il faut pour atteindre le niveau suivant", "missing": "Points manquants", "minimal": "Plus petit lot d’actions",
        "to_verify": "Reste à vérifier", "plan": "Plan d’action", "action": "Action", "effort": "Effort", "mode": "Qui",
        "how": "Comment", "blocks": "bloque le niveau suivant", "detail": "Détail des critères", "criterion": "Critère",
        "status": "Statut", "evidence": "Preuve", "rationale": "Justification", "extensions": "Critères d’extension et personnalisés (hors calcul du niveau)",
        "unknown": "Non vérifié", "needs": "Accès requis", "method": "Méthode", "none": "Aucun.", "counted": "compté",
        "not_counted": "non compté", "before": "Depuis l’évaluation précédente", "trend": "Évolution", "trend_title": "Taux de points à chaque évaluation",
        "date": "Date", "version": "Règles", "pillar_moves": "Piliers qui ont bougé", "assessor": "Évalué par",
        "rules_changed": "Les règles ont changé entre les deux évaluations. Une partie de l’écart vient des règles, pas du dépôt.",
        "pf_trend": "Depuis la précédente", "pf_stale": "plus de {n} jours", "pf_history": "Portefeuilles précédents", "pf_rate": "Taux moyen", "improved": "En progrès", "regressed": "En recul",
        "atlas_core": "Niveau Atlas de base", "access": "Accès", "all": "Tous", "filter": "Filtrer", "search": "Rechercher…",
        "per_app": "Par application", "generated": "généré le", "overridden": "fixé par la configuration du dépôt",
        "method_text": "Chaque critère vaut réussi (2), partiel (1) ou échoué (0). Les critères sans objet et non vérifiés sortent du calcul. "
                       "Un niveau est atteint quand ses critères obtiennent au moins {thr} % des points et que tous les niveaux inférieurs sont atteints. "
                       "Le modèle est l’échelle de l’Atlas AI SDLC (sdlc.edebost.com, CC BY 4.0). C’est une proposition, pas une norme. "
                       "Les statuts ont été jugés par un agent de code à partir des preuves relevées : vérifiez la preuve avant d’agir sur un statut.",
        "mode_auto": "agent seul", "mode_guided": "agent avec vos réponses", "mode_human": "décision d’équipe",
        "top_actions": "Premières actions", "level_reached_max": "Niveau le plus haut atteint.",
        "level0": "Le niveau 1 n’est pas atteint : {rate} % de ses points, pour un seuil de {thr} %.",
        "colon": " :", "pf_title": "portefeuille", "pf_repos": "dépôts", "pf_repo1": "dépôt", "pf_repo": "Dépôt", "pf_mean": "niveau moyen, arrondi à l’entier inférieur",
        "pf_weakest": "Pilier le plus faible", "pf_blockers": "Blocages", "pf_common": "Critères qui bloquent le plus de dépôts",
    },
}
ICON = {"pass": "✅", "partial": "🟡", "fail": "❌", "na": "➖", "unknown": "❔"}


def pct(x):
    return "—" if x is None else "%d %%" % round(x * 100)


def cell(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def render_md(res, kind):
    t = T.get(res.get("lang"), T["en"])
    st = res["model"]["statuses"]
    L, tot, lv = [], res["totals"], res["level"]
    repo = res["repo"]
    L.append("# %s — %s" % (t["title"], repo.get("name") or ""))
    L.append("")
    L.append("**%s %d — %s** · %s %s · %s `%s` · %s %s" % (
        t["level"], lv["achieved"], lv["name"], pct(tot["rate"]), t["of_points"], t["profile"], res["profile"],
        t["generated"], res["generated"][:10]))
    meta = []
    if repo.get("commit"):
        meta.append("%s `%s`%s" % (t["commit"], repo["commit"][:10], " (+ local changes)" if repo.get("dirty") else ""))
    meta.append("%s%s %s" % (t["access"], t["colon"], ", ".join(res.get("access", []))))
    if res.get("assessor"):
        a = res["assessor"]
        meta.append("%s%s %s" % (t["assessor"], t["colon"], " · ".join(x for x in (a.get("agent"), a.get("model")) if x)))
    if res["profile"] != "atlas":
        meta.append("%s: %d" % (t["atlas_core"], lv["atlas_core"]))
    L += ["", " · ".join(meta), "", "> " + lv["summary"]]
    if lv["provisional"]:
        L += ["", "> ⚠️ " + t["provisional"]]
    if res.get("previous"):
        p = res["previous"]
        when = (p.get("generated") or "")[:10]
        L += ["", "## " + t["before"] + (" (%s)" % when if when else ""), "",
              "- %s%s %s → %s · %s%s %s → %s" % (t["level"], t["colon"], p.get("level"), lv["achieved"], t["rate"], t["colon"], pct(p.get("rate")), pct(tot["rate"])),
              "- %s%s %s" % (t["improved"], t["colon"], ", ".join("`%s`" % i for i in p["improved"]) or "—"),
              "- %s%s %s" % (t["regressed"], t["colon"], ", ".join("`%s`" % i for i in p["regressed"]) or "—")]
        if p.get("pillars"):
            L.append("- %s%s %s" % (t["pillar_moves"], t["colon"], " · ".join("%s %s → %s" % (m["name"], pct(m["before"]), pct(m["after"])) for m in p["pillars"])))
        if p.get("rules_changed"):
            L += ["", "> ⚠️ " + t["rules_changed"]]
    hist = [h for h in res.get("history") or [] if h.get("rate") is not None]
    if len(hist) > 1:
        L += ["", "### " + t["trend"], "", "| %s | %s | %s | %s | %s |" % (t["date"], t["commit"].capitalize(), t["level"], t["rate"], t["version"]), "|---|---|---|---|---|"]
        for h in hist[-10:]:
            L.append("| %s | %s | %s | %s | %s |" % ((h.get("generated") or "")[:10], "`%s`" % h["commit"][:10] if h.get("commit") else "—",
                                                h.get("level"), pct(h.get("rate")), h.get("skill_version") or "—"))
    L += ["", "## " + t["levels"], "", "| %s | %s | %s | %s | %s |" % (t["level"], t["rate"], t["threshold"], t["reached"], t["criteria"]),
          "|---|---|---|---|---|"]
    for l in res["levels"]:
        L.append("| %d — %s | %s | %d %% | %s%s | %d |" % (l["level"], l["name"], pct(l["rate"]), round(res["threshold"] * 100),
                 t["yes"] if l["reached"] else t["no"], " ⚠️" if l["provisional"] else "", l["criteria"]))
    if any(l["provisional"] for l in res["levels"]):
        L += ["", "⚠️ = " + t["provisional"]]
    L += ["", "## " + t["pillars"], "", "| %s | %s | ✅ | 🟡 | ❌ | ➖ | ❔ |" % (t["pillar"], t["rate"]), "|---|---|---|---|---|---|---|"]
    for p in res["pillars"]:
        c = p["counts"]
        L.append("| %s | %s | %d | %d | %d | %d | %d |" % (p["name"], pct(p["rate"]), c["pass"], c["partial"], c["fail"], c["na"], c["unknown"]))
    scored = [a for a in res["apps"] if a.get("level") is not None]
    if scored:
        L += ["", "## " + t["apps"], "", "| %s | %s | %s | %s | %s |" % (t["app"], t["kind"], t["stack"], t["level"], t["rate"]), "|---|---|---|---|---|"]
        for a in res["apps"]:
            stack = ", ".join((a.get("frameworks") or []) + (a.get("languages") or []))
            L.append("| `%s` | %s | %s | %s | %s |" % (a["path"], a.get("kind") or "", stack,
                     "%d — %s" % (a["level"], a["level_name"]) if a.get("level") is not None else "—", pct(a.get("rate"))))
    titles = {r["id"]: r["title"] for r in res["criteria"]}
    L += ["", "## " + t["path_title"], ""]
    if not res["path"]:
        L.append(t["level_reached_max"])
    for p in res["path"]:
        L.append("**%s %d — %s** · %s %s · %s %s" % (t["level"], p["level"], p["name"], t["rate"], pct(p["rate"]), t["missing"] + t["colon"], p["missing_points"]))
        L.append("")
        L.append("- %s%s %s" % (t["minimal"], t["colon"], "; ".join("%s (`%s`)" % (titles.get(i, i), i) for i in p["minimal_set"]) or "—"))
        if p["to_verify"]:
            L.append("- %s: %s" % (t["to_verify"], ", ".join("`%s`" % i for i in p["to_verify"])))
        L.append("")
    acts = res["actions"]
    if kind == "summary":
        acts = [a for a in acts if a["counted"]][:5]
    L += ["## " + (t["top_actions"] if kind == "summary" else t["plan"]), ""]
    if acts:
        L += ["| # | %s | %s | %s | %s | %s | %s |" % (t["action"], t["level"], t["pillar"], t["effort"], t["mode"], t["how"]), "|---|---|---|---|---|---|---|"]
        pn = {p["id"]: p["name"] for p in res["pillars"]}
        for a in acts:
            L.append("| %d | %s %s`%s`%s | %d | %s | %s | %s | %s |" % (
                a["rank"], ICON[a["status"]], cell(a["title"]) + " ", a["id"],
                (" ⛔" if a["blocks_next_level"] else "") + ("" if a["counted"] else " _(%s)_" % t["not_counted"]),
                a["level"], pn.get(a["pillar"], a["pillar"]), a["effort"], t["mode_" + a["mode"]], cell(a["hint"])))
        L += ["", "⛔ = " + t["blocks"]]
    else:
        L.append(t["none"])
    if kind != "summary":
        def table(rows):
            out = ["| %s | %s | %s | %s | %s |" % (t["status"], t["criterion"], t["level"], t["evidence"], t["rationale"]), "|---|---|---|---|---|"]
            for r in rows:
                score = " (%d/%d)" % (r["numerator"], r["denominator"]) if r["denominator"] > 1 else ""
                out.append("| %s %s%s | %s `%s` | %d | %s | %s |" % (ICON[r["status"]], st[r["status"]], score, cell(r["title"]), r["id"],
                           r["level"], cell(r["evidence"]), cell(r["rationale"]) + (" _(%s)_" % t["overridden"] if r["overridden"] else "")))
                for path, a in (r.get("apps") or {}).items():
                    out.append("| ↳ %s %s | `%s` |  | %s | %s |" % (ICON[a["status"]], st[a["status"]], path, cell(a.get("evidence")), cell(a.get("rationale"))))
            return out
        keep = (lambda r: r["status"] in ("fail", "partial", "unknown")) if kind == "gaps" else (lambda r: True)
        L += ["", "## " + t["detail"]]
        for p in res["pillars"]:
            rows = [r for r in res["criteria"] if r["pillar"] == p["id"] and r["counted"] and keep(r)]
            if rows:
                L += ["", "### %s%s" % (p["name"], "" if p["rate"] is None else " — " + pct(p["rate"])), ""] + table(rows)
        extra = [r for r in res["criteria"] if not r["counted"] and keep(r)]
        if extra:
            L += ["", "## " + t["extensions"], ""] + table(extra)
        if res["unknown"]:
            L += ["", "## " + t["unknown"], "", "| %s | %s | %s | %s |" % (t["criterion"], t["level"], t["needs"], t["rationale"]), "|---|---|---|---|"]
            for u in res["unknown"]:
                L.append("| %s `%s`%s | %d | %s | %s |" % (cell(u["title"]), u["id"], "" if u.get("counted", True) else " _(%s)_" % t["not_counted"],
                         u["level"], NEEDS_ACCESS.get(u["needs"], u["needs"]), cell(u["rationale"])))
    L += ["", "## " + t["method"], "", t["method_text"].format(thr=round(res["threshold"] * 100)), "",
          "agent-readiness %s · %s" % (res["skill_version"], res["model"]["source"]), ""]
    return "\n".join(L)


def render_html(res, kind):
    tpl = (ASSETS / "report.html").read_text(encoding="utf-8")
    payload = dict(res, t=T.get(res.get("lang"), T["en"]), report_kind=kind)
    data = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    title = "%s — %s" % (payload["t"]["title"], res["repo"].get("name") or "")
    return tpl.replace("__TITLE__", title.replace("<", "&lt;")).replace("__LANG__", res.get("lang", "en")).replace("/*__DATA__*/null", data)


def find_browser():
    cands = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge", "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"]
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge", "brave-browser"):
        w = shutil.which(name)
        if w:
            cands.insert(0, w)
    for env in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(env)
        if base:
            cands += [os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"),
                      os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe")]
    for c in cands:
        if os.path.isfile(c):
            return c
    return None


def render_pdf(html_path, pdf_path):
    browser = os.environ.get("AGENT_READINESS_BROWSER") or find_browser()
    if browser:
        url = Path(html_path).resolve().as_uri() + "#print"
        for flag in ("--headless=new", "--headless"):
            try:
                subprocess.run([browser, flag, "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=4000",
                                "--print-to-pdf=%s" % pdf_path, url], capture_output=True, timeout=90)
            except (OSError, subprocess.SubprocessError):
                continue
            if os.path.isfile(pdf_path) and os.path.getsize(pdf_path) > 1000:
                return "chromium"
    if shutil.which("wkhtmltopdf"):
        r = run(["wkhtmltopdf", "--quiet", "--enable-local-file-access", str(html_path), str(pdf_path)], timeout=90)
        if r is not None and os.path.isfile(pdf_path):
            return "wkhtmltopdf"
    return None


def cmd_render(args):
    res = load_json(args.results)
    if args.lang and args.lang != res.get("lang"):
        print("note: titles and questions keep the language chosen at `score` time (%s); rerun `score --lang %s` to change them" % (res.get("lang"), args.lang))
        res["lang"] = args.lang
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    formats = [f.strip() for f in args.formats.split(",") if f.strip()]
    name = args.name
    written = []
    if "md" in formats:
        (out / (name + ".md")).write_text(render_md(res, args.report), encoding="utf-8")
        written.append(out / (name + ".md"))
    if "json" in formats:
        write_json(out / (name + ".json"), res)
        written.append(out / (name + ".json"))
    html_path = out / (name + ".html")
    if "html" in formats or "pdf" in formats:
        html_path.write_text(render_html(res, args.report), encoding="utf-8")
        if "html" in formats:
            written.append(html_path)
    if "pdf" in formats:
        engine = render_pdf(html_path, str(out / (name + ".pdf")))
        if engine:
            written.append(out / (name + ".pdf"))
        else:
            print("pdf: no Chromium-based browser or wkhtmltopdf found. Open %s and print to PDF, "
                  "or set AGENT_READINESS_BROWSER to a browser binary." % html_path)
        if "html" not in formats and engine:
            html_path.unlink()
    for w in written:
        print("wrote %s" % w)


# ------------------------------------------------------------------- briefs

GROUPS = [("ci", "CI workflow files"), ("hooks", "git hook configuration"), ("task_runner", "task runner file"),
          ("agent_instructions", "agent instruction files"), ("agent_permissions", "agent configuration"),
          ("agent_hooks", "agent configuration"), ("mcp", "agent configuration"), ("dep_update", "dependency bot configuration"),
          ("linter", "lint configuration"), ("formatter", "lint configuration"), ("typecheck", "lint configuration"),
          ("complexity", "lint configuration"), ("readme", "README"), ("gitignore", ".gitignore")]


def conflict_group(c):
    for sig, label in GROUPS:
        if sig in c.get("signals", []):
            return label
    return "pillar " + c["pillar"]


def cmd_briefs(args):
    res = load_json(args.results)
    config = load_config(args.repo or ".", args.config)
    _, crits = load_catalogue(config)
    by_id = {c["id"]: c for c in crits}
    rid = {r["id"]: r for r in res["criteria"]}
    acts = res["actions"]
    if args.ids:
        want = set(args.ids.split(","))
        acts = [a for a in acts if a["id"] in want]
    elif args.select == "next":
        ids = {i for p in res["path"][:1] for i in p["minimal_set"]}
        acts = [a for a in acts if a["id"] in ids]
    elif args.select == "target":
        acts = [a for a in acts if a["within_target"] and a["counted"]]
    if args.max_effort:
        acts = [a for a in acts if EFFORT_ORDER[a["effort"]] <= EFFORT_ORDER[args.max_effort]]
    if args.modes:
        acts = [a for a in acts if a["mode"] in args.modes.split(",")]
    out = Path(args.out)
    (out / "briefs").mkdir(parents=True, exist_ok=True)
    repo = res["repo"]
    index, tickets = [], []
    for n, a in enumerate(acts, 1):
        r, c = rid[a["id"]], by_id.get(a["id"], {})
        group = conflict_group(c) if c else "pillar " + a["pillar"]
        state = ["- Status: %s. %s" % (r["status"], r["rationale"])]
        if r["evidence"]:
            state.append("- Evidence: %s" % r["evidence"])
        for path, pa in (r.get("apps") or {}).items():
            state.append("- `%s`: %s. %s %s" % (path, pa["status"], pa.get("rationale", ""), ("(%s)" % pa["evidence"]) if pa.get("evidence") else ""))
        body = "\n".join([
            "# %s" % r["title"], "",
            "Criterion `%s` · level %d · pillar %s · effort %s · %s" % (r["id"], r["level"], r["pillar"], a["effort"], res["model"]["fix_modes"].get(a["mode"], a["mode"])),
            "", "## Goal", "", r["question"], "", "## Current state", "",
            "Repository `%s`%s." % (repo.get("name"), " at commit `%s`" % repo["commit"][:10] if repo.get("commit") else ""), ""] + state + [
            "", "## Done when", "", r["pass_when"] or "The question above can be answered yes, with evidence.",
            "", "## Suggested approach", "", a["hint"] or "Read the criterion and the current state, then propose the smallest change that satisfies it.",
            "", "## Rules", "",
            "- Stay within this criterion. Do not fix other gaps you notice; list them at the end instead.",
            "- Follow the repository's own instruction files and conventions. Reuse the tools already in place before adding a new one.",
            "- Never invent project facts (owners, decisions, policies, pitfalls). Ask the user, or leave a clearly marked placeholder and say so.",
            "- Never write a secret into a file. Never weaken an existing check to make something pass.",
            "- Work on a branch. Do not commit, push or open a pull request unless the person who gave you this brief asked for it.",
            "- Files in the same conflict group (%s) are edited by other briefs too: do not run those briefs at the same time." % group,
            "", "## Verify", "",
            "1. Run the repository's own checks (lint, types, tests) and report their output.",
            "2. Show the evidence that now satisfies the criterion: file and line, or the command and its result.",
            "3. Report what you changed, what you could not do, and any question left for the team.", ""])
        fname = "%02d-%s.md" % (n, a["id"])
        (out / "briefs" / fname).write_text(body, encoding="utf-8")
        index.append((fname, a, group))
        tickets.append({"id": a["id"], "title": "[agent-readiness] %s" % r["title"], "body": body,
                        "labels": ["agent-readiness", "pillar:" + a["pillar"], "level:%d" % a["level"], "effort:" + a["effort"]]})
    lines = ["# Briefs", "", "One self-contained brief per action. Briefs that share a conflict group must run one after another; the others can run in parallel.", "",
             "| Brief | Level | Effort | Who | Conflict group |", "|---|---|---|---|---|"]
    for fname, a, group in index:
        lines.append("| [%s](briefs/%s) | %d | %s | %s | %s |" % (a["title"], fname, a["level"], a["effort"], a["mode"], group))
    (out / "briefs.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_json(out / "tickets.json", tickets)
    print("wrote %d brief(s) to %s, plus briefs.md and tickets.json" % (len(index), out / "briefs"))


# ---------------------------------------------------------------- portfolio

def cmd_portfolio(args):
    items = [load_json(p) for p in args.results]
    if not items:
        die("no results file given")
    lang = args.lang or items[0].get("lang", "en")
    t = T.get(lang, T["en"])
    now = datetime.datetime.now().astimezone()
    rows = []
    for r in items:
        weakest = min((p for p in r["pillars"] if p["rate"] is not None), key=lambda p: p["rate"], default=None)
        try:
            age = (now - datetime.datetime.fromisoformat(r["generated"])).days
        except (ValueError, TypeError):
            age = None
        pv = r.get("previous") or {}
        rows.append({"repo": r["repo"].get("name"), "level": r["level"]["achieved"], "level_name": r["level"]["name"],
                     "rate": r["totals"]["rate"], "provisional": r["level"]["provisional"], "profile": r["profile"],
                     "apps": len([a for a in r["apps"] if a.get("scored")]) or 1,
                     "weakest_pillar": weakest["name"] if weakest else None,
                     "blockers": [a["id"] for a in r["actions"] if a["blocks_next_level"]],
                     "generated": r["generated"], "age_days": age, "stale": age is not None and age > STALE_DAYS,
                     "previous": {k: pv.get(k) for k in ("generated", "level", "rate", "rules_changed")} if pv else None,
                     "regressed": pv.get("regressed", [])})
    levels = [r["level"] for r in rows]
    rates = [r["rate"] for r in rows if r["rate"] is not None]
    summary = {"schema": "agent-readiness/portfolio@1", "generated": now.isoformat(timespec="seconds"), "repositories": len(rows),
               "mean_level_floor": math.floor(sum(levels) / len(levels)), "mean_rate": round(sum(rates) / len(rates), 4) if rates else None,
               "min_level": min(levels), "max_level": max(levels), "rows": rows}
    common = {}
    for r in rows:
        for b in r["blockers"]:
            common[b] = common.get(b, 0) + 1
    summary["common_blockers"] = sorted(common.items(), key=lambda kv: -kv[1])[:10]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    hist = []
    if not args.no_history:
        hist = read_history(out / HISTORY_NAME)
        entry = {"schema": "agent-readiness/portfolio-history@1", "generated": summary["generated"], "repositories": len(rows),
                 "level": summary["mean_level_floor"], "rate": summary["mean_rate"],
                 "repos": {r["repo"]: [r["level"], r["rate"]] for r in rows}}
        if hist and (hist[-1].get("generated") or "")[:10] == entry["generated"][:10]:
            hist.pop()
        hist.append(entry)
        (out / HISTORY_NAME).write_text("".join(json.dumps(h, ensure_ascii=False, separators=(",", ":")) + "\n" for h in hist), encoding="utf-8")
        summary["history"] = [{k: h.get(k) for k in ("generated", "repositories", "level", "rate")} for h in hist][-HISTORY_SHOWN:]
    write_json(out / "portfolio.json", summary)

    def moved(r):
        pv = r["previous"]
        if not pv or pv.get("rate") is None or r["rate"] is None:
            return "—"
        d = round(r["rate"] * 100) - round(pv["rate"] * 100)
        txt = "%s%s" % ("▲ +%d" % d if d > 0 else "▼ −%d" % -d if d < 0 else "=", " pts" if d else "")
        if pv.get("level") is not None and pv["level"] != r["level"]:
            txt += " · %s %s → %s" % (t["level"].lower(), pv["level"], r["level"])
        return txt + (" ✱" if pv.get("rules_changed") else "")

    L = ["# %s — %s" % (t["title"], t["pf_title"]), "",
         "%d %s · %s (%s) : **%d** · min %d · max %d · %s%s %s" % (
             len(rows), t["pf_repos"] if len(rows) > 1 else t["pf_repo1"], t["level"], t["pf_mean"], summary["mean_level_floor"],
             summary["min_level"], summary["max_level"], t["pf_rate"].lower(), t["colon"], pct(summary["mean_rate"])),
         "", "| %s | %s | %s | %s | %s | %s | %s | %s |" % (t["pf_repo"], t["level"], t["rate"], t["pf_trend"], t["apps"], t["pf_weakest"], t["pf_blockers"], t["date"]),
         "|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["level"], r["rate"] or 0)):
        L.append("| %s | %d — %s%s | %s | %s | %d | %s | %d | %s%s |" % (
            r["repo"], r["level"], r["level_name"], " ⚠️" if r["provisional"] else "", pct(r["rate"]), moved(r), r["apps"],
            r["weakest_pillar"] or "—", len(r["blockers"]), (r["generated"] or "")[:10],
            " (%s)" % t["pf_stale"].format(n=STALE_DAYS) if r["stale"] else ""))
    if any((r["previous"] or {}).get("rules_changed") for r in rows):
        L += ["", "✱ = " + t["rules_changed"]]
    if summary["common_blockers"]:
        L += ["", "## " + t["pf_common"], ""]
        L += ["- `%s` : %d %s" % (k, v, t["pf_repos"] if v > 1 else t["pf_repo1"]) for k, v in summary["common_blockers"]]
    if len(hist) > 1:
        L += ["", "## " + t["pf_history"], "", "| %s | %s | %s | %s |" % (t["date"], t["pf_repo"], t["level"], t["pf_rate"]), "|---|---|---|---|"]
        L += ["| %s | %d | %s | %s |" % ((h.get("generated") or "")[:10], h.get("repositories") or 0, h.get("level"), pct(h.get("rate"))) for h in hist[-10:]]
    (out / "portfolio.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("wrote %s and %s" % (out / "portfolio.md", out / "portfolio.json"))


def cmd_history(args):
    path = Path(args.file) if args.file else Path(args.out) / HISTORY_NAME
    rows = read_history(path)
    if not rows:
        die("no history at %s (it is written by `score`)" % path)
    if args.json:
        print(json.dumps(rows[-args.last:], ensure_ascii=False, indent=1))
        return
    print("%-10s  %-10s  %-5s  %-5s  %-8s  %-7s  %s" % ("date", "commit", "level", "rate", "profile", "rules", "pass/partial/fail"))
    for h in rows[-args.last:]:
        c = h.get("counts") or {}
        print("%-10s  %-10s  %-5s  %-5s  %-8s  %-7s  %s" % (
            (h.get("generated") or "")[:10], (h.get("commit") or "-")[:10], h.get("level"),
            "n/a" if h.get("rate") is None else "%d%%" % round(h["rate"] * 100), h.get("profile") or h.get("repositories") or "",
            h.get("skill_version") or "", "/".join(str(c.get(k, "")) for k in ("pass", "partial", "fail")) if c else ""))


def cmd_catalogue(args):
    config = load_config(args.repo or ".", args.config)
    model, crits = load_catalogue(config)
    lang = args.lang
    print("# Criteria (%d)\n" % len(crits))
    for p in model["pillars"]:
        sel = [c for c in crits if c["pillar"] == p["id"]]
        if not sel:
            continue
        print("## %s\n" % tr(p["name"], lang))
        print("| Id | Level | Origin | Scope | Needs | Question |\n|---|---|---|---|---|---|")
        for c in sorted(sel, key=lambda c: (c["level"], c["origin"] != "atlas")):
            print("| `%s` | %d | %s | %s | %s | %s |" % (c["id"], c["level"], c["origin"], c["scope"], c["needs"], cell(tr(c.get("question") or c.get("title"), lang))))
        print()


# --------------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(prog="readiness.py", description="Agent readiness: collect, score, render. No network access.")
    ap.add_argument("--version", action="version", version=VERSION)
    sub = ap.add_subparsers(dest="cmd")

    def common(p):
        p.add_argument("--repo", default=None, help="repository root (default: from the findings, else current directory)")
        p.add_argument("--config", default=None, help="path to a config file (default: <repo>/%s)" % CONFIG_NAME)

    p = sub.add_parser("collect", help="scan the repository and write evidence.json and a findings template")
    p.add_argument("--repo", default=".")
    p.add_argument("--config", default=None)
    p.add_argument("--out", required=True)
    p.add_argument("--pillars", default="", help="comma-separated pillar ids to restrict the template")
    p.add_argument("--force", action="store_true", help="overwrite an existing findings.json")
    p.set_defaults(fn=cmd_collect)

    p = sub.add_parser("validate", help="check a filled-in findings file")
    common(p)
    p.add_argument("--findings", required=True)
    p.set_defaults(fn=cmd_validate)

    p = sub.add_parser("score", help="compute levels, pillar rates and the action plan")
    common(p)
    p.add_argument("--findings", required=True)
    p.add_argument("--out", required=True, help="output directory, or a .json file path")
    p.add_argument("--profile", default=None, help="atlas (default) or extended")
    p.add_argument("--pillars", default="")
    p.add_argument("--unknown", choices=["exclude", "fail"], default=None, help="how unverified criteria count (default: exclude)")
    p.add_argument("--target", type=int, default=None, help="target level for the action plan (default: next level)")
    p.add_argument("--previous", default=None, help="results.json to compare with (default: the last comparable entry of the history)")
    p.add_argument("--lang", choices=["en", "fr"], default=None)
    p.add_argument("--lenient", action="store_true", help="score even if some findings are invalid")
    p.add_argument("--fail-under", type=int, default=None, help="exit with code 3 if the level is under this value")
    p.add_argument("--fail-on-regression", action="store_true", help="exit with code 3 if a criterion lost points since the previous assessment")
    p.add_argument("--history", default=None, help="history file (default: %s next to results.json)" % HISTORY_NAME)
    p.add_argument("--no-history", action="store_true", help="do not read or write the history file")
    p.set_defaults(fn=cmd_score)

    p = sub.add_parser("render", help="write the report in the requested formats")
    p.add_argument("--results", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--formats", default="md", help="comma-separated: md,html,json,pdf")
    p.add_argument("--report", choices=["full", "summary", "gaps"], default="full")
    p.add_argument("--lang", choices=["en", "fr"], default=None)
    p.add_argument("--name", default="report")
    p.set_defaults(fn=cmd_render)

    p = sub.add_parser("briefs", help="write one brief per action, plus tickets.json")
    common(p)
    p.add_argument("--results", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--select", choices=["next", "target", "all"], default="next", help="next: shortest set to the next level")
    p.add_argument("--ids", default="")
    p.add_argument("--max-effort", choices=["S", "M", "L"], default=None)
    p.add_argument("--modes", default="", help="comma-separated: auto,guided,human")
    p.set_defaults(fn=cmd_briefs)

    p = sub.add_parser("portfolio", help="summarise several results.json files")
    p.add_argument("results", nargs="+")
    p.add_argument("--out", required=True)
    p.add_argument("--lang", choices=["en", "fr"], default=None)
    p.add_argument("--no-history", action="store_true", help="do not read or write %s in the output directory" % HISTORY_NAME)
    p.set_defaults(fn=cmd_portfolio)

    p = sub.add_parser("history", help="print the assessments recorded by `score`")
    p.add_argument("--out", default=".agent-readiness", help="directory that holds %s" % HISTORY_NAME)
    p.add_argument("--file", default=None, help="history file, instead of --out")
    p.add_argument("--last", type=int, default=20)
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_history)

    p = sub.add_parser("catalogue", help="print the criteria as Markdown")
    common(p)
    p.add_argument("--lang", choices=["en", "fr"], default="en")
    p.set_defaults(fn=cmd_catalogue)

    args = ap.parse_args(argv)
    if not getattr(args, "fn", None):
        ap.print_help()
        return 2
    args.fn(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
