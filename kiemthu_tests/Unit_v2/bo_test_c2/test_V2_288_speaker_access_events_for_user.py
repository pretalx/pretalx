# V2-288 (speaker_access_events_for_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.event.domain.queries.team as team_queries
from pretalx.event.domain.queries.team import speaker_access_events_for_user

pytestmark = pytest.mark.unit


def test_c2_branch_administrator_true(monkeypatch):
    # Phủ nhánh L12→L13 (Đúng)
    all_qs = object()
    fake_event = SimpleNamespace(
        objects=SimpleNamespace(all=MagicMock(return_value=all_qs), filter=MagicMock())
    )
    monkeypatch.setattr(team_queries, "Event", fake_event)
    user = SimpleNamespace(
        is_administrator=True, teams=SimpleNamespace(all=MagicMock())
    )

    assert speaker_access_events_for_user(user=user) is all_qs
    fake_event.objects.all.assert_called_once_with()
    user.teams.all.assert_not_called()


def test_c2_branch_administrator_false(monkeypatch):
    # Phủ nhánh L12→L15 (Sai)
    final_qs = object()
    rev_res = MagicMock()
    rev_res.values.return_value = [99]
    fin_res = MagicMock()
    fin_res.distinct.return_value = final_qs

    fake_event = SimpleNamespace(
        objects=SimpleNamespace(
            all=MagicMock(),
            filter=MagicMock(side_effect=[rev_res, fin_res]),
        )
    )
    monkeypatch.setattr(team_queries, "Event", fake_event)

    reviewer_teams = MagicMock()
    reviewer_teams.filter.return_value.values_list.return_value = []
    teams = MagicMock()
    teams.filter.side_effect = [
        MagicMock(values_list=MagicMock(return_value=[])),
        MagicMock(values_list=MagicMock(return_value=[])),
        reviewer_teams,
    ]
    user = SimpleNamespace(
        is_administrator=False,
        teams=SimpleNamespace(all=MagicMock(return_value=teams)),
    )

    assert speaker_access_events_for_user(user=user) is final_qs
    fake_event.objects.all.assert_not_called()
    assert fake_event.objects.filter.call_count == 2
    fin_res.distinct.assert_called_once_with()
