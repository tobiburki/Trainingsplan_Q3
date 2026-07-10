from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List, Optional

DEFAULT_CSV = Path(__file__).resolve().parent.parent / "training_log.csv"


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def load_entries(csv_path: Optional[Path] = None) -> List[Dict[str, object]]:
    path = csv_path or DEFAULT_CSV
    if not path.exists():
        return []

    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        entries: List[Dict[str, object]] = []
        for row in reader:
            normalized = dict(row)
            if "week" in normalized and normalized["week"]:
                normalized["week"] = int(normalized["week"])
            if "quality" in normalized and normalized["quality"]:
                normalized["quality"] = int(normalized["quality"])
            entries.append(normalized)
        return entries


def append_entry(entry: Dict[str, object], csv_path: Optional[Path] = None) -> None:
    path = csv_path or DEFAULT_CSV
    _ensure_parent(path)

    fieldnames = [
        "date",
        "week",
        "day",
        "plan",
        "status",
        "quality",
        "notes",
    ]

    file_exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow({key: entry.get(key, "") for key in fieldnames})
