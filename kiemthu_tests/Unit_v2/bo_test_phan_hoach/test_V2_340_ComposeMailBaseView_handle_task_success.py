"""V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `result` (`render_failures = result.get("render_failures", 0)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.utils.translation import override

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

pytestmark = pytest.mark.unit


def _run(monkeypatch, result):
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    with override("en"):
        view.handle_task_success(req, result)

    return req, super_mock, warn_mock


def test_v2_340_bb_01_missing_render_failures_key(monkeypatch):
    """V2-340-BB-01: result không có key 'render_failures' -> không cảnh báo."""
    req, super_mock, warn_mock = _run(monkeypatch, {})
    super_mock.assert_called_once_with(req, {})
    warn_mock.assert_not_called()


def test_v2_340_bb_02_zero_render_failures(monkeypatch):
    """V2-340-BB-02: render_failures == 0 -> không cảnh báo."""
    result = {"render_failures": 0}
    req, super_mock, warn_mock = _run(monkeypatch, result)
    super_mock.assert_called_once_with(req, result)
    warn_mock.assert_not_called()


def test_v2_340_bb_03_single_render_failure(monkeypatch):
    """V2-340-BB-03: render_failures == 1 -> cảnh báo số ít."""
    result = {"render_failures": 1}
    req, super_mock, warn_mock = _run(monkeypatch, result)
    super_mock.assert_called_once_with(req, result)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate one email, most likely because the session has not been scheduled yet.",
    )


def test_v2_340_bb_04_multiple_render_failures(monkeypatch):
    """V2-340-BB-04: render_failures >= 2 (5) -> cảnh báo số nhiều."""
    result = {"render_failures": 5}
    req, super_mock, warn_mock = _run(monkeypatch, result)
    super_mock.assert_called_once_with(req, result)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 5 emails, most likely because their sessions have not been scheduled yet.",
    )
