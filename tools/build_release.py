"""Build both ZIPs and inventories from committed files only. Never publish."""

import hashlib
import json
import subprocess
import sys
import uuid
import zipfile
from pathlib import Path

NAMES = ("atlas-agent-readiness", "agent-readiness")


def git(*args):
    return subprocess.check_output(["git", *args])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build(destination, name, revision):
    prefix = f"skills/{name}/"
    version = json.loads(git("show", f"{revision}:package.json"))["version"]
    tree = git("ls-tree", "-r", "-z", revision, "--", prefix, "LICENSE", "NOTICE")
    entries = {}
    for entry in tree.decode().split("\0"):
        if not entry:
            continue
        metadata, path = entry.split("\t", 1)
        mode, kind, oid = metadata.split()
        if mode not in ("100644", "100755") or kind != "blob":
            raise ValueError(f"Unexpected file type for {path}")
        entries[name + "/" + path.removeprefix(prefix)] = git("cat-file", "blob", oid)
    for required in ("SKILL.md", "scripts/readiness.py", "NOTICE", "LICENSE"):
        if name + "/" + required not in entries:
            raise ValueError(f"Missing {required}")
    archive = destination / (name + ".zip")
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for path, content in sorted(entries.items()):
            z.writestr(path, content)
    sha = digest(archive.read_bytes())
    components = []
    with zipfile.ZipFile(archive) as z:
        for path in sorted(entries):
            content = z.read(path)
            if content != entries[path]:
                raise ValueError(f"Archive differs from source at {path}")
            components.append(
                {"type": "file", "name": path, "hashes": [{"alg": "SHA-256", "content": digest(content)}]}
            )
    manifest = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "serialNumber": uuid.uuid4().urn,
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "name": name,
                "version": version,
                "hashes": [{"alg": "SHA-256", "content": sha}],
            }
        },
        "components": components,
    }
    with (destination / (name + ".cdx.json")).open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
    with archive.with_suffix(".zip.sha256").open("x", encoding="utf-8") as stream:
        stream.write(f"{sha}  {archive.name}\n")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    head = git("rev-parse", "HEAD").decode().strip()
    for package in NAMES:
        build(out, package, head)
