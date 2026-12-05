"""V2-127 (are_featured_submissions_visible) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.is_public, event.get_feature_flag('show_featured'), is_agenda_visible(user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
