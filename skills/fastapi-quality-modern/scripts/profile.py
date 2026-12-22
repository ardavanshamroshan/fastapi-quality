"""Summarize selected package metadata without importing a target or emitting sources."""

import argparse
import json
import re
import tomllib
from pathlib import Path

TRACKED = frozenset(
    "fastapi starlette pydantic pydantic-settings sqlalchemy alembic sqlmodel "
    "httpx httpx2 anyio uvicorn gunicorn celery redis pytest pytest-asyncio "
    "ruff mypy pyright pydd-web pydump-dd".split()
)


def package_name(raw):
    if isinstance(raw, str):
        match = re.match(r"\s*([A-Za-z0-9._-]+)(?=\s|\[|@|[<>=~!;(]|$)", raw)
        if match:
            name = re.sub(r"[-_.]+", "-", match[1]).lower()
            if name in TRACKED:
                return name
    return None


def numeric_spec(value):
    if isinstance(value, str) and re.fullmatch(r"[0-9.,*!=~<>^ |+-]{1,100}", value):
        return value
    return None


def profile(root):
    if not root.is_dir():
        raise ValueError("Expected package directory")
    report = {"python_constraint": None, "declared_names": {}, "locks": {}, "skipped": []}
    for filename in ("pyproject.toml", "requirements.txt", "uv.lock", "poetry.lock"):
        path = root / filename
        if path.is_symlink():
            report["skipped"].append(filename)
            continue
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8-sig")
            if filename == "requirements.txt":
                entries = text.splitlines()
            elif filename == "pyproject.toml":
                project = tomllib.loads(text).get("project", {})
                report["python_constraint"] = numeric_spec(project.get("requires-python"))
                entries = project.get("dependencies", [])
                if not isinstance(entries, list):
                    raise ValueError
            else:
                packages = tomllib.loads(text).get("package", [])
                versions = {}
                for pkg in packages:
                    name = package_name(pkg.get("name"))
                    if name:
                        version = numeric_spec(pkg.get("version")) or "check manually"
                        versions.setdefault(name, set()).add(version)
                report["locks"][filename] = {k: sorted(v) for k, v in versions.items()}
                continue
            report["declared_names"][filename] = sorted(
                {name for entry in entries if (name := package_name(entry))}
            )
        except (ValueError, AttributeError, TypeError, OSError):
            report["skipped"].append(filename)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("Expected a local package directory")
    print(json.dumps(profile(args.root), indent=2, sort_keys=True))
