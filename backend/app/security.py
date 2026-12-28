"""Small, dependency-free safety boundaries for local research tooling."""
from __future__ import annotations

import os
from pathlib import Path


def trusted_strategy_code_enabled() -> bool:
    """Only explicitly trusted, private installations may execute user Python."""
    return os.getenv("ALLOW_TRUSTED_STRATEGY_CODE", "").strip().lower() == "true"


def resolve_static_file(root: Path, path: str) -> Path | None:
    """Return only an existing file contained by root (including symlink checks)."""
    if not path:
        return None
    try:
        root = root.resolve()
        candidate = (root / path).resolve()
        if not candidate.is_relative_to(root) or not candidate.is_file():
            return None
        return candidate
    except (OSError, RuntimeError, ValueError):
        return None
