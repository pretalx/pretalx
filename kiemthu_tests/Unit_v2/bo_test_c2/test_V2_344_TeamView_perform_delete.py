# V2-344 (TeamView.perform_delete) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit


def _make_view(monkeypatch, warnings_list):
    warning_calls = []
    success_calls = []
    monkeypatch.setattr(organiser_views.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        organiser_views, "check_access_permissions", lambda org: warnings_list
    )
    monkeypatch.setattr(
        organiser_views.messages, "success", lambda req, msg: success_calls.append(str(msg))
    )
    monkeypatch.setattr(
        organiser_views.messages, "warning", lambda req, msg: warning_calls.append(msg)
    )

    view = TeamView()
    view.object = SimpleNamespace(
        log_action=MagicMock(),
        invites=SimpleNamespace(all=lambda: SimpleNamespace(delete=MagicMock())),
        delete=MagicMock(),
    )
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1), organiser=SimpleNamespace())
    return view, success_calls, warning_calls


def test_c2_loop_L183_zero_iterations(monkeypatch):
    """Phủ nhánh L183->L185 (thoát vòng lặp ngay): 0 lần lặp."""
    view, success_calls, warning_calls = _make_view(monkeypatch, [])

    assert view.perform_delete() is True
    assert success_calls == ["The team was removed."]
    assert warning_calls == []


def test_c2_loop_L183_one_and_two_iterations(monkeypatch):
    """Phủ nhánh L183->L184 (lặp) và L183->L185 (thoát sau 1 và 2 lần lặp)."""
    view1, _, warning_calls1 = _make_view(monkeypatch, [("a", "msg-1")])
    assert view1.perform_delete() is True
    assert warning_calls1 == ["msg-1"]

    view2, _, warning_calls2 = _make_view(monkeypatch, [("a", "msg-1"), ("b", "msg-2")])
    assert view2.perform_delete() is True
    assert warning_calls2 == ["msg-1", "msg-2"]
