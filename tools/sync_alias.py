"""Materialize the old, independently installable skill. The CLI copies a single folder."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills"
SOURCE = ROOT / "atlas-agent-readiness"
ALIAS = ROOT / "agent-readiness"


def package(root):
    return {
        path.relative_to(root): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.name not in ("NOTICE", "LICENSE", ".DS_Store")
    }


def expected_alias():
    files = package(SOURCE)
    md = Path("SKILL.md")
    files[md] = (
        files[md]
        .replace(b"name: atlas-agent-readiness\n", b"name: agent-readiness\n", 1)
        .replace(b"metadata:\n", b'metadata:\n  internal: "true"\n', 1)
        .replace(
            b"description: >-\n",
            b"description: >-\n  Compatibility name for Atlas Agent Readiness. Prefer atlas-agent-readiness if both are installed.\n",
            1,
        )
    )
    return files


if __name__ == "__main__":
    files = expected_alias()
    for name in package(ALIAS).keys() - files.keys():
        raise SystemExit(f"Remove obsolete alias file after review: {name}")
    for name, content in files.items():
        dest = ALIAS / name
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_bytes(content)
