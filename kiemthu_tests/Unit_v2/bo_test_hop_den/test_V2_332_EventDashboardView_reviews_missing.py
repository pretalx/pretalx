"""V2-332 (EventDashboardView.reviews_missing) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.user & self.request.event (vai trò reviewer qua user_reviewer_teams_in_event), Tập bài chưa review của user trong event (khi P2)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import dashboard as dashboard_views

from pretalx.orga.views.dashboard import EventDashboardView

pytestmark = pytest.mark.unit

def _make_view():
    view = EventDashboardView()
    view.request = SimpleNamespace(
        user=SimpleNamespace(pk=1),
        event=SimpleNamespace(slug="ev"),
    )
    return view

def test_v2_332_bb_01_not_a_reviewer(monkeypatch):
    """V2-332-BB-01: user không thuộc reviewer team nào -> trả 0, không gọi unreviewed_submissions_for_user."""
    view = _make_view()
    unreviewed_mock = MagicMock()
    monkeypatch.setattr(dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [])
    monkeypatch.setattr(dashboard_views, "unreviewed_submissions_for_user", unreviewed_mock)

    assert view.reviews_missing == 0
    unreviewed_mock.assert_not_called()

def test_v2_332_bb_02_reviewer_with_missing_reviews(monkeypatch):
    """V2-332-BB-02: user là reviewer và có 5 bài chưa review -> trả 5."""
    view = _make_view()
    monkeypatch.setattr(
        dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [SimpleNamespace(pk=10)]
    )
    monkeypatch.setattr(
        dashboard_views,
        "unreviewed_submissions_for_user",
        lambda e, u: SimpleNamespace(count=lambda: 5),
    )

    assert view.reviews_missing == 5

def test_v2_332_bb_03_reviewer_with_zero_missing_reviews(monkeypatch):
    """V2-332-BB-03: user là reviewer và không còn bài chưa review -> trả 0."""
    view = _make_view()
    monkeypatch.setattr(
        dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [SimpleNamespace(pk=10)]
    )
    monkeypatch.setattr(
        dashboard_views,
        "unreviewed_submissions_for_user",
        lambda e, u: SimpleNamespace(count=lambda: 0),
    )

    assert view.reviews_missing == 0
