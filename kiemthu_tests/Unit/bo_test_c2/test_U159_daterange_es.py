# U159 (daterange_es) — Bộ test Hộp trắng (C2)
from datetime import date
import pytest
from pretalx.common.text.daterange import daterange_es


pytestmark = pytest.mark.unit


def test_daterange_es_same_day(monkeypatch):
    monkeypatch.setattr(
        "pretalx.common.text.daterange._date",
        lambda value, fmt: f"{value.isoformat()}:{fmt}",
    )

    result = daterange_es(date(2025, 5, 10), date(2025, 5, 10))

    assert result == "2025-05-10:DATE_FORMAT"


def test_daterange_es_same_month(monkeypatch):
    monkeypatch.setattr(
        "pretalx.common.text.daterange._date",
        lambda value, fmt: f"{value.day if fmt == 'j' else value.strftime('%B') if fmt == 'F' else value.year}",
    )

    result = daterange_es(date(2025, 5, 10), date(2025, 5, 12))

    assert result == "10 - 12 de May de 2025"


def test_daterange_es_same_year_different_month(monkeypatch):
    monkeypatch.setattr(
        "pretalx.common.text.daterange._date",
        lambda value, fmt: f"{value.day if fmt == 'j' else value.strftime('%B') if fmt == 'F' else value.year}",
    )

    result = daterange_es(date(2025, 5, 30), date(2025, 6, 2))

    assert result == "30 de May - 2 de June de 2025"


def test_daterange_es_different_year():
    assert daterange_es(date(2025, 12, 31), date(2026, 1, 2)) == ""
