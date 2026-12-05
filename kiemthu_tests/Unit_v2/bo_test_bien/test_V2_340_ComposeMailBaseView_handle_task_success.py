"""V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `result` (`render_failures = result.get("render_failures", 0)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.utils.translation import override

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

pytestmark = pytest.mark.unit


def _run(monkeypatch, count):
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()
    result = {"render_failures": count}

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    with override("en"):
        view.handle_task_success(req, result)

    super_mock.assert_called_once_with(req, result)
    return req, warn_mock


def test_v2_340_bb_05_boundary_zero(monkeypatch):
    """V2-340-BB-05 (Biên): render_failures = 0 -> không cảnh báo."""
    _, warn_mock = _run(monkeypatch, 0)
    warn_mock.assert_not_called()


def test_v2_340_bb_06_near_boundary_one(monkeypatch):
    """V2-340-BB-06 (Cận biên): render_failures = 1 (0+1 / biên số ít) -> cảnh báo số ít."""
    req, warn_mock = _run(monkeypatch, 1)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate one email, most likely because the session has not been scheduled yet.",
    )


def test_v2_340_bb_07_near_boundary_two(monkeypatch):
    """V2-340-BB-07 (Cận biên): render_failures = 2 (1+1 / biên số nhiều) -> cảnh báo số nhiều."""
    req, warn_mock = _run(monkeypatch, 2)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.",
    )
