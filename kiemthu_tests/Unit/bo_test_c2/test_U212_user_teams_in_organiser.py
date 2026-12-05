# U212 (user_teams_in_organiser) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.domain.queries.team import user_teams_in_organiser


pytestmark = pytest.mark.unit


def test_user_teams_in_organiser_filters_by_organiser_and_extra_fields():
    matching = SimpleNamespace(organiser_id=10, can_change_teams=True, is_reviewer=False)
    wrong_flag = SimpleNamespace(
        organiser_id=10, can_change_teams=False, is_reviewer=False
    )
    wrong_org = SimpleNamespace(organiser_id=20, can_change_teams=True, is_reviewer=False)
    user = SimpleNamespace(cached_teams=[matching, wrong_flag, wrong_org])
    organiser = SimpleNamespace(pk=10)

    assert user_teams_in_organiser(user, organiser, can_change_teams=True) == [matching]
    assert user_teams_in_organiser(user, organiser) == [matching, wrong_flag]
