"""V2-336 (EventWizard.post) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.storage.get_step_data("localisation")` và giá trị `<prefix>-timezone` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-336 (EventWizard.post) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit


def _make_view(step_data):
    view = EventWizard()
    view.storage = SimpleNamespace(get_step_data=lambda step: step_data)
    view.get_form_prefix = lambda step: step
    return view


def test_v2_336_bb_01_valid_timezone(monkeypatch):
    """V2-336-BB-01: stored có timezone hợp lệ -> gọi timezone.activate và super().post."""
    view = _make_view({"localisation-timezone": "Europe/Berlin"})
    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_called_once_with("Europe/Berlin")
    super_mock.assert_called_once_with(req)


def test_v2_336_bb_02_invalid_timezone_key_error_suppressed(monkeypatch):
    """V2-336-BB-02: timezone.activate ném KeyError -> bị suppress, vẫn gọi super().post."""
    view = _make_view({"localisation-timezone": "Invalid/Zone"})
    activate_mock = MagicMock(side_effect=KeyError("Invalid/Zone"))
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_called_once_with("Invalid/Zone")
    super_mock.assert_called_once_with(req)


def test_v2_336_bb_03_invalid_timezone_value_error_suppressed(monkeypatch):
    """V2-336-BB-03: timezone.activate ném ValueError -> bị suppress, vẫn gọi super().post."""
    view = _make_view({"localisation-timezone": "bad-tz"})
    activate_mock = MagicMock(side_effect=ValueError("bad tz"))
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_called_once_with("bad-tz")
    super_mock.assert_called_once_with(req)


def test_v2_336_bb_04_step_data_none(monkeypatch):
    """V2-336-BB-04: get_step_data('localisation') trả None -> không gọi timezone.activate."""
    view = _make_view(None)
    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_not_called()
    super_mock.assert_called_once_with(req)


def test_v2_336_bb_05_empty_timezone_string(monkeypatch):
    """V2-336-BB-05: timezone là chuỗi rỗng '' -> không gọi timezone.activate."""
    view = _make_view({"localisation-timezone": ""})
    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_not_called()
    super_mock.assert_called_once_with(req)
