# Biến đầu vào được kiểm thử: `self.all_events`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-295 · Team.events — Bộ test Phân hoạch (Black-box)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event.models.organiser import Team


def test_V2_295_BB_01_all_events_true():
    """V2-295-BB-01: all_events=True -> trả về organiser.events.all()."""
    org_qs = ["ev1", "ev2"]
    org_events = MagicMock()
    org_events.all.return_value = org_qs
    limit_events = MagicMock()
    limit_events.all.return_value = ["ev1"]

    team = SimpleNamespace(
        all_events=True,
        organiser=SimpleNamespace(events=org_events),
        limit_events=limit_events,
    )

    result = Team.events.func(team)

    assert result == org_qs
    org_events.all.assert_called_once_with()
    limit_events.all.assert_not_called()


def test_V2_295_BB_02_all_events_false():
    """V2-295-BB-02: all_events=False -> trả về limit_events.all()."""
    lim_qs = ["ev1"]
    org_events = MagicMock()
    org_events.all.return_value = ["ev1", "ev2"]
    limit_events = MagicMock()
    limit_events.all.return_value = lim_qs

    team = SimpleNamespace(
        all_events=False,
        organiser=SimpleNamespace(events=org_events),
        limit_events=limit_events,
    )

    result = Team.events.func(team)

    assert result == lim_qs
    limit_events.all.assert_called_once_with()
    org_events.all.assert_not_called()
