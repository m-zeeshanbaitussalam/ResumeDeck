"""Session store health & footprint auditor (ResumeDeck addition)."""

from __future__ import annotations

import os
from pathlib import Path


def audit_session_dir(path: str | Path) -> dict[str, object]:
    root = Path(path)
    if not root.exists():
        return {"path": str(root), "exists": False, "file_count": 0, "total_bytes": 0, "largest_bytes": 0}
    count = 0
    total = 0
    largest = 0
    for dp, _, files in os.walk(root):
        for name in files:
            p = Path(dp) / name
            try:
                sz = p.stat().st_size
            except OSError:
                continue
            count += 1
            total += sz
            if sz > largest:
                largest = sz
    return {
        "path": str(root),
        "exists": True,
        "file_count": count,
        "total_bytes": total,
        "largest_bytes": largest,
    }
