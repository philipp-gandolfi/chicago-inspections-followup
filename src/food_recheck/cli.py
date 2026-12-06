"""Command line: food-recheck demo | reorder FILE.csv | fetch."""

from __future__ import annotations

import argparse
from importlib import resources
from pathlib import Path

from food_recheck import __version__
from food_recheck.recheck import Result, fetch, read, reorder


def render(r: Result, label: str) -> str:
    if r.mean_days_earlier is None:
        return f"{label}: {r.inspections} inspections, no critical violations to compare."
    return (
        f"{label}: {r.inspections} inspections, {r.critical} with a critical violation; "
        f"in score order they would have been found {r.mean_days_earlier:+.2f} days earlier on "
        f"average, {r.share_found_earlier:.0%} of them earlier."
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="food-recheck")
    parser.add_argument("--version", action="version", version=f"food-recheck {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="run the comparison on two bundled MODEL score sets")
    r = sub.add_parser("reorder", help="run the comparison on a scored CSV")
    r.add_argument("path", type=Path)
    f = sub.add_parser("fetch", help="download inspections for a window")
    f.add_argument("--since", required=True)
    f.add_argument("--until", required=True)
    f.add_argument("--destination", type=Path, default=Path("fetched"))
    args = parser.parse_args(argv)
    if args.command == "fetch":
        print(f"Wrote {fetch(args.since, args.until, args.destination)}")
        return 0
    if args.command == "reorder":
        print(render(reorder(read(args.path)), str(args.path)))
        return 0
    base = resources.files("food_recheck").joinpath("examples")
    print("MODEL data: invented inspections; the scores are invented, not the city's model.")
    with resources.as_file(base) as folder:
        for name in ("informative", "uninformative"):
            print(render(reorder(read(folder / f"model_{name}.csv")), f"{name} scores"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
