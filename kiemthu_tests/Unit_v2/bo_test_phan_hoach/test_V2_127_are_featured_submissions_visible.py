# V2-127 (are_featured_submissions_visible) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.agenda import rules as agenda_rules
from pretalx.agenda.rules import are_featured_submissions_visible

pytestmark = pytest.mark.unit


def _make_event(is_public=True, show_featured="pre_schedule", current_schedule=None):
    return SimpleNamespace(
        is_public=is_public,
        current_schedule=current_schedule,
        get_feature_flag=lambda key: show_featured if key == "show_featured" else None,
    )


def test_V2_127_BB_01():
    event = _make_event(is_public=False, show_featured="always")
    assert are_featured_submissions_visible(SimpleNamespace(), event) is False


def test_V2_127_BB_02():
    event = _make_event(is_public=True, show_featured="never")
    assert are_featured_submissions_visible(SimpleNamespace(), event) is False


def test_V2_127_BB_03():
    event = _make_event(is_public=True, show_featured="always")
    assert are_featured_submissions_visible(SimpleNamespace(), event) is True


def test_V2_127_BB_04(monkeypatch):
    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: False)
    event = _make_event(
        is_public=True, show_featured="pre_schedule", current_schedule=object()
    )
    assert are_featured_submissions_visible(SimpleNamespace(), event) is True


def test_V2_127_BB_05(monkeypatch):
    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: True)
    event = _make_event(
        is_public=True, show_featured="pre_schedule", current_schedule=None
    )
    assert are_featured_submissions_visible(SimpleNamespace(), event) is True


def test_V2_127_BB_06(monkeypatch):
    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: True)
    event = _make_event(
        is_public=True, show_featured="pre_schedule", current_schedule=object()
    )
    assert are_featured_submissions_visible(SimpleNamespace(), event) is False
