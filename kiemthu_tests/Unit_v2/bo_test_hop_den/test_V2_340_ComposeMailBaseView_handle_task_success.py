"""V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): result (render_failures = result.get("render_failures", 0)), `result` (`render_failures = result.get("render_failures", 0)`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.utils.translation import override
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_bva(monkeypatch, count):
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
    _, warn_mock = _run_bva(monkeypatch, 0)
    warn_mock.assert_not_called()

def test_v2_340_bb_06_near_boundary_one(monkeypatch):
    """V2-340-BB-06 (Cận biên): render_failures = 1 (0+1 / biên số ít) -> cảnh báo số ít."""
    req, warn_mock = _run_bva(monkeypatch, 1)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate one email, most likely because the session has not been scheduled yet.",
    )

def test_v2_340_bb_07_near_boundary_two(monkeypatch):
    """V2-340-BB-07 (Cận biên): render_failures = 2 (1+1 / biên số nhiều) -> cảnh báo số nhiều."""
    req, warn_mock = _run_bva(monkeypatch, 2)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.",
    )
