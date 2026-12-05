# U362 (SubmitterAccessCodeTable.value_submission_types) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('names', [['Talk'], ['Talk', 'Workshop']], ids=['U362-BB-03', 'U362-BB-04'])
def test_value_submission_types(event, orga_user, names):
    code = SubmitterAccessCodeFactory(event=event)
    code.submission_types.set(
        [SubmissionTypeFactory(event=event, name=n) for n in names]
    )
    table = SubmitterAccessCodeTable([], event=event, user=orga_user)
    result = table.value_submission_types(code)
    assert isinstance(result, list)
    assert sorted(str(n) for n in result) == sorted(names)
