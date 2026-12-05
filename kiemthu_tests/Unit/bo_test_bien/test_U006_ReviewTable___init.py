# U006 (ReviewTable.__init__) — Bộ test Biên & Cận biên


from decimal import Decimal


import pytest


from pretalx.orga.tables.submission import ReviewTable, SubmissionTable


from pretalx.person.models import User


from pretalx.submission.enums import SubmissionStates


from tests.factories import (
    ReviewFactory,
    ReviewScoreCategoryFactory,
    ReviewScoreFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
    UserFactory,
)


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


MOD = "pretalx.orga.tables.submission"


def mock_perms(mocker, user, perms):
    return mocker.patch.object(
        user, "has_perm", side_effect=lambda perm, obj=None: perms.get(perm, False)
    )


def flat_table(event, **kwargs):
    kwargs.setdefault("can_see_all_reviews", True)
    for key in ("is_reviewer", "can_view_speakers", "can_accept_submissions"):
        kwargs.setdefault(key, False)
    kwargs.setdefault("independent_categories", [])
    data = kwargs.pop("data", event.submissions.all())
    return ReviewTable(data, event=event, user=kwargs.pop("user", None), **kwargs)


def add_review(sub, values, user=None):
    review = ReviewFactory(submission=sub, **({"user": user} if user else {}))
    for cat, value in values.items():
        review.scores.add(ReviewScoreFactory(category=cat, value=value))
    return review


def score_table(event, sub, cats, **kwargs):
    return flat_table(
        event, data=event.submissions.filter(pk=sub.pk), independent_categories=cats, **kwargs
    )


@pytest.fixture
def s1(event):
    return SubmissionFactory(event=event)


@pytest.fixture
def c1(event):
    return ReviewScoreCategoryFactory(event=event, is_independent=True)


@pytest.mark.django_db
@pytest.mark.parametrize('count', [0, 2], ids=['U006-BB-08', 'U006-BB-10'])
def test_independent_columns(event, orga_user, count):
    cats = [ReviewScoreCategoryFactory(event=event, is_independent=True) for __ in range(count)]
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user, independent_categories=cats
    )
    names = [n for n, __ in table.columns.items() if n.startswith("independent_score_")]
    assert names == [f"independent_score_{c.pk}" for c in cats]


@pytest.mark.django_db
@pytest.mark.parametrize('submitted, expected', [(0, False), (1, True)], ids=['U006-BB-09', 'U006-BB-11'])
def test_can_accept_submissions(event, orga_user, mocker, submitted, expected):
    if submitted:
        SubmissionFactory(event=event, state=SubmissionStates.SUBMITTED)
    mock_perms(mocker, orga_user, {"submission.accept_or_reject_submission": True})
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user, can_accept_submissions=None
    )
    assert table.can_accept_submissions is expected
    assert ("actions" in [n for n, __ in table.columns.items()]) is expected
