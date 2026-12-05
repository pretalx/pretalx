# U036 (ReviewTable._load_all_scores) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('method, values, expected', [('mean', [3], 3.0), ('mean', [Decimal('2.25')], 2.2), ('median', [1, 2], 1.5), ('mean', [Decimal('2.26')], 2.3)], ids=['U036-BB-05', 'U036-BB-06', 'U036-BB-07', 'U036-BB-08'])
def test_load_scores_rounding(event, s1, c1, method, values, expected):
    for v in values:
        add_review(s1, {c1: v})
    table = score_table(event, s1, [c1], aggregate_method=method)
    table._load_all_scores()
    assert table._scores_cache[s1.pk][c1.pk] == expected
