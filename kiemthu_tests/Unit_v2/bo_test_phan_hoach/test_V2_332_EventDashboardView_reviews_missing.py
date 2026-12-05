"""V2-332 (EventDashboardView.reviews_missing) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.request.user` & `self.request.event` (vai trò reviewer qua `user_reviewer_teams_in_event`), Tập bài chưa review của user trong event (khi P2) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-332 (EventDashboardView.reviews_missing) — Bộ test Phân hoạch (Equivalence Partitioning)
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
