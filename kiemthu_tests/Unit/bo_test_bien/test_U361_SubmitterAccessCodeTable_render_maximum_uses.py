# U361 (SubmitterAccessCodeTable.render_maximum_uses) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable


from tests.factories import SubmissionTypeFactory, SubmitterAccessCodeFactory


from tests.factories import EventFactory, TeamFactory, UserFactory


from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")


@pytest.fixture
def orga_user(event):
    return make_orga_user(event)


@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


@pytest.mark.django_db
@pytest.mark.parametrize('maximum, expected', [(1, 1), (0, '∞'), (2, 2)], ids=['U361-BB-03', 'U361-BB-04', 'U361-BB-05'])
def test_render_maximum_uses(event, orga_user, maximum, expected):
    table = SubmitterAccessCodeTable([], event=event, user=orga_user)
    assert table.render_maximum_uses(SimpleNamespace(maximum_uses=maximum)) == expected
