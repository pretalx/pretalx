# U213 (can_view_speaker_names) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.domain.queries import team as team_queries
from pretalx.orga.rules import can_view_speaker_names


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("teams", "phase", "expected"),
    (
        ([SimpleNamespace(force_hide_speaker_names=True)], SimpleNamespace(can_see_speaker_names=True), False),
        ([SimpleNamespace(force_hide_speaker_names=False)], SimpleNamespace(can_see_speaker_names=True), True),
        ([], SimpleNamespace(can_see_speaker_names=True), True),
        ([], SimpleNamespace(can_see_speaker_names=False), False),
        ([], None, False),
    ),
)
def test_can_view_speaker_names_branches(monkeypatch, teams, phase, expected):
    event = SimpleNamespace(active_review_phase=phase)
    obj = SimpleNamespace(event=event)
    monkeypatch.setattr(
        team_queries, "user_reviewer_teams_in_event", lambda user, ev: teams
    )

    assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected
