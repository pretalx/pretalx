# V2-127 (are_featured_submissions_visible) — Bộ test Hộp trắng (C2)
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


def test_c2_not_public_or_never():
    """Phủ nhánh L14→L15 (Đúng) cho cả 2 điều kiện con: not is_public và show_featured=='never'."""
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(), _make_event(is_public=False, show_featured="always")
        )
        is False
    )
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(), _make_event(is_public=True, show_featured="never")
        )
        is False
    )


def test_c2_always():
    """Phủ nhánh L14→L16 (Sai) và L16→L17 (Đúng)."""
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(), _make_event(is_public=True, show_featured="always")
        )
        is True
    )


def test_c2_fallback_expression(monkeypatch):
    """Phủ nhánh L14→L16 (Sai) và L16→L18 (Sai) với cả 3 tổ hợp của biểu thức or."""
    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: False)
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(),
            _make_event(
                is_public=True, show_featured="pre_schedule", current_schedule=object()
            ),
        )
        is True
    )

    monkeypatch.setattr(agenda_rules, "is_agenda_visible", lambda u, e: True)
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(),
            _make_event(
                is_public=True, show_featured="pre_schedule", current_schedule=None
            ),
        )
        is True
    )
    assert (
        are_featured_submissions_visible(
            SimpleNamespace(),
            _make_event(
                is_public=True, show_featured="pre_schedule", current_schedule=object()
            ),
        )
        is False
    )
