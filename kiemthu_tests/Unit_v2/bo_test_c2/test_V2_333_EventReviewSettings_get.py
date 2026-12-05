# V2-333 (EventReviewSettings.get) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import HttpResponse

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventReviewSettings

pytestmark = pytest.mark.unit


def test_v2_333_c2_branch_true_htmx_table_content(monkeypatch):
    """Nhánh C2: L338→L339 (Đúng) - is_htmx và target bắt đầu bằng 'table-content'."""
    view = EventReviewSettings()
    view.table = "TBL"
    req = SimpleNamespace(get_full_path=lambda: "/review/?q=1")
    resp = HttpResponse("ok")

    monkeypatch.setattr(event_views, "is_htmx", lambda r: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda r: "table-content-1")
    monkeypatch.setattr(event_views, "render", MagicMock(return_value=resp))

    out = view.get(req)
    assert out is resp
    assert out["HX-Push-Url"] == "/review/?q=1"


def test_v2_333_c2_branch_false_not_htmx(monkeypatch):
    """Nhánh C2: L338→L346 (Sai) - is_htmx là False."""
    view = EventReviewSettings()
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER")

    monkeypatch.setattr(event_views, "is_htmx", lambda r: False)
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    assert view.get(req, "x", y=1) == "SUPER"
    super_mock.assert_called_once_with(req, "x", y=1)


def test_v2_333_c2_branch_false_wrong_target(monkeypatch):
    """Nhánh C2: L338→L346 (Sai) - is_htmx là True nhưng target không khớp tiền tố."""
    view = EventReviewSettings()
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER")

    monkeypatch.setattr(event_views, "is_htmx", lambda r: True)
    monkeypatch.setattr(event_views, "get_htmx_target", lambda r: "other")
    monkeypatch.setattr(EventReviewSettings.__mro__[1], "get", super_mock, raising=False)

    assert view.get(req) == "SUPER"
    super_mock.assert_called_once_with(req)
