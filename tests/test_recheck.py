from datetime import date

from food_recheck.cli import main
from food_recheck.recheck import Inspection, reorder


def ins(i: str, day: int, critical: bool, score: float) -> Inspection:
    return Inspection(i, date(2026, 3, day), critical, score)


def test_perfect_score_moves_violations_forward() -> None:
    r = reorder([ins("a", 1, False, 0.1), ins("b", 2, False, 0.2), ins("c", 3, True, 0.9)])
    assert r.mean_days_earlier == 2 and r.share_found_earlier == 1.0 and r.critical == 1


def test_reversed_score_moves_them_back() -> None:
    r = reorder([ins("a", 1, True, 0.1), ins("b", 2, False, 0.5), ins("c", 3, False, 0.9)])
    assert r.mean_days_earlier == -2


def test_capacity_per_day_is_kept() -> None:
    r = reorder([ins("a", 1, False, 0.1), ins("b", 1, True, 0.9)])
    assert r.mean_days_earlier == 0


def test_no_critical_and_empty() -> None:
    assert reorder([ins("a", 1, False, 1.0)]).mean_days_earlier is None
    assert reorder([]).inspections == 0


def test_demo(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["demo"]) == 0
    out = capsys.readouterr().out
    assert "informative scores" in out and "uninformative scores" in out
