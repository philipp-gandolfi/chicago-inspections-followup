"""The reordering comparison: would inspecting in score order find critical violations sooner?

Keep the inspection days and the daily capacity that actually happened. Reassign the same
inspections to those days in descending score order. For every inspection that found a
critical violation, compare the actual day with the day it would have had. The mean
difference is the number of days earlier (positive) or later (negative) the violation would
have been found. This reproduces the logic of a reordering evaluation; it is not the city's
code.
"""

from __future__ import annotations

import csv
import json
import statistics
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

DATASET = "https://data.cityofchicago.org/resource/4ijn-s7e5.json"


@dataclass(frozen=True)
class Inspection:
    id: str
    day: date
    critical: bool
    score: float


@dataclass(frozen=True)
class Result:
    inspections: int
    critical: int
    mean_days_earlier: float | None
    share_found_earlier: float | None


def reorder(inspections: list[Inspection]) -> Result:
    if not inspections:
        return Result(0, 0, None, None)
    slots = sorted(i.day for i in inspections)
    by_score = sorted(inspections, key=lambda i: (-i.score, i.day, i.id))
    new_day = {i.id: slots[n] for n, i in enumerate(by_score)}
    gains = [(i.day - new_day[i.id]).days for i in inspections if i.critical]
    if not gains:
        return Result(len(inspections), 0, None, None)
    return Result(
        inspections=len(inspections),
        critical=len(gains),
        mean_days_earlier=round(statistics.mean(gains), 2),
        share_found_earlier=round(sum(g > 0 for g in gains) / len(gains), 3),
    )


def read(path: Path) -> list[Inspection]:
    """CSV with id, day (YYYY-MM-DD), critical (true/false) and score from any model."""
    with path.open(newline="") as handle:
        return [
            Inspection(
                id=r["id"],
                day=date.fromisoformat(r["day"]),
                critical=r["critical"].strip().lower() == "true",
                score=float(r["score"]),
            )
            for r in csv.DictReader(handle)
        ]


def fetch(
    since: str, until: str, destination: Path, limit: int = 50000
) -> Path:  # pragma: no cover
    """Download inspections in a window from the City of Chicago's portal for scoring."""
    query = urllib.parse.urlencode(
        {
            "$where": f"inspection_date between '{since}' and '{until}'",
            "$limit": str(limit),
        }
    )
    with urllib.request.urlopen(f"{DATASET}?{query}", timeout=120) as response:
        records: list[dict[str, Any]] = json.load(response)
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / f"food_inspections_{since}_{until}.json"
    path.write_text(json.dumps(records))
    return path
