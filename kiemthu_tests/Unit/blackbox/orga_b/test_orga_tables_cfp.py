from types import SimpleNamespace

import pytest

from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable
from tests.factories import SubmissionTypeFactory, SubmitterAccessCodeFactory


@pytest.mark.django_db
@pytest.mark.parametrize(
    "maximum, expected",
    [(10, 10), (None, "∞"), (1, 1), (0, "∞"), (2, 2)],
    ids=[f"U361-BB-0{i}" for i in range(1, 6)],
)
def test_render_maximum_uses(event, orga_user, maximum, expected):
    table = SubmitterAccessCodeTable([], event=event, user=orga_user)
    assert table.render_maximum_uses(SimpleNamespace(maximum_uses=maximum)) == expected


@pytest.mark.django_db
@pytest.mark.parametrize(
    "names",
    [[], ["Talk", "Workshop", "Panel"], ["Talk"], ["Talk", "Workshop"]],
    ids=[f"U362-BB-0{i}" for i in range(1, 5)],
)
def test_value_submission_types(event, orga_user, names):
    code = SubmitterAccessCodeFactory(event=event)
    code.submission_types.set(
        [SubmissionTypeFactory(event=event, name=n) for n in names]
    )
    table = SubmitterAccessCodeTable([], event=event, user=orga_user)
    result = table.value_submission_types(code)
    assert isinstance(result, list)
    assert sorted(str(n) for n in result) == sorted(names)


@pytest.mark.django_db
def test_U363_BB_01(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    TrackTable([], event=event, user=orga_user)
    event.feature_flags["attendee_signup"] = True
    table = TrackTable([], event=event, user=orga_user)
    assert isinstance(table.exclude, list)
    assert "attendee_signup_required" not in table.exclude
    assert "attendee_signup_required" not in (TrackTable._meta.exclude or ())


@pytest.mark.django_db
def test_U363_BB_02(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    table = TrackTable([], event=event, user=orga_user)
    assert "attendee_signup_required" in table.exclude
