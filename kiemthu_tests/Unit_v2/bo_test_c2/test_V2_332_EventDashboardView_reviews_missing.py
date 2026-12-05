# V2-332 (EventDashboardView.reviews_missing) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import dashboard as dashboard_views
from pretalx.orga.views.dashboard import EventDashboardView

pytestmark = pytest.mark.unit


def test_v2_332_c2_branch_true_not_reviewer(monkeypatch):
    """Nhánh C2: L199→L200 (Đúng) - not is_reviewer là True -> trả về 0."""
    view = EventDashboardView()
    view.request = SimpleNamespace(user="U", event="E")
    unreviewed_mock = MagicMock()
    monkeypatch.setattr(dashboard_views, "user_reviewer_teams_in_event", lambda u, e: [])
    monkeypatch.setattr(dashboard_views, "unreviewed_submissions_for_user", unreviewed_mock)

    assert view.reviews_missing == 0
    unreviewed_mock.assert_not_called()


def test_v2_332_c2_branch_false_is_reviewer(monkeypatch):
    """Nhánh C2: L199→L201 (Sai) - not is_reviewer là False -> gọi unreviewed_submissions_for_user().count()."""
    view = EventDashboardView()
    view.request = SimpleNamespace(user="U", event="E")
    monkeypatch.setattr(dashboard_views, "user_reviewer_teams_in_event", lambda u, e: ["team1"])
    unreviewed_mock = MagicMock(return_value=SimpleNamespace(count=lambda: 3))
    monkeypatch.setattr(dashboard_views, "unreviewed_submissions_for_user", unreviewed_mock)

    assert view.reviews_missing == 3
    unreviewed_mock.assert_called_once_with("E", "U")
