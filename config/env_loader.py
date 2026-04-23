"""Minimal .env loader (no extra dependencies)."""

from __future__ import annotations

import os
from pathlib import Path


def load_dotenv_file(path: Path, *, override: bool = False) -> None:
    """Parse KEY=VALUE lines into os.environ."""
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        if not key:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if override or key not in os.environ:
            os.environ[key] = value


def load_standard_env(project_root: Path) -> None:
    """Load `.env.test` first, then `.env` (later file overrides)."""
    load_dotenv_file(project_root / ".env.test", override=False)
    load_dotenv_file(project_root / ".env", override=True)
