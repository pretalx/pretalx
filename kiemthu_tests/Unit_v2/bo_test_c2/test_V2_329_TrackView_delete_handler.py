# V2-329 (TrackView.delete_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db.models.deletion import ProtectedError

from pretalx.orga.views import cfp as cfp_views
from pretalx.orga.views.cfp import TrackView

pytestmark = pytest.mark.unit


def test_v2_329_c2_branch_true_cannot_delete(monkeypatch):
    """Nhánh C2: L732→L733 (Đúng) - not can_delete_track(self.object) là True."""
    view = TrackView()
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock(return_value="DEL_VIEW")
    err_mock = MagicMock()

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: False)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)

    req = SimpleNamespace()
    assert view.delete_handler(req, "a", k=2) == "DEL_VIEW"
    err_mock.assert_called_once()
    view.delete_view.assert_called_once_with(req, "a", k=2)


def test_v2_329_c2_branch_false_super_succeeds(monkeypatch):
    """Nhánh C2: L732→L737 (Sai) - can_delete_track là True và super().delete_handler thành công."""
    view = TrackView()
    view.object = SimpleNamespace(pk=2)
    view.delete_view = MagicMock(return_value="DEL_VIEW")
    super_mock = MagicMock(return_value="SUPER_OK")

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.delete_handler(req, "a", k=2) == "SUPER_OK"
    super_mock.assert_called_once_with(req, "a", k=2)


def test_v2_329_c2_branch_false_protected_error(monkeypatch):
    """Nhánh C2: L732→L737 (Sai) + except ProtectedError (L739)."""
    view = TrackView()
    view.object = SimpleNamespace(pk=3)
    view.delete_view = MagicMock(return_value="DEL_VIEW_FALLBACK")
    err_mock = MagicMock()
    super_mock = MagicMock(side_effect=ProtectedError("protected", set()))

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.delete_handler(req) == "DEL_VIEW_FALLBACK"
    err_mock.assert_called_once()
    view.delete_view.assert_called_once_with(req)
