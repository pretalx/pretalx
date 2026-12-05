# U036 (ReviewTable._load_all_scores) — Bộ test Phân hoạch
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
def test_U036_BB_01(event, s1, c1):
    for v in (1, 2, 4):
        add_review(s1, {c1: v})
    table = score_table(event, s1, [c1], aggregate_method="mean")
    table._load_all_scores()
    assert table._scores_cache == {s1.pk: {c1.pk: 2.3}}


@pytest.mark.django_db
def test_U036_BB_02(event, s1, c1):
    c3 = ReviewScoreCategoryFactory(event=event, is_independent=False)
    add_review(s1, {c1: 3, c3: 5})
    table = score_table(event, s1, [c1], aggregate_method="median")
    table._load_all_scores()
    assert table._scores_cache == {s1.pk: {c1.pk: 3}}


@pytest.mark.django_db
def test_U036_BB_03(event, s1, c1):
    c3 = ReviewScoreCategoryFactory(event=event, is_independent=False)
    u = UserFactory()
    add_review(s1, {c1: 3, c3: 5}, user=u)
    add_review(s1, {c1: 1})
    table = score_table(event, s1, [c1], can_see_all_reviews=False, request_user=u)
    table._load_all_scores()
    assert table._scores_cache == {s1.pk: {c1.pk: 3}}


@pytest.mark.django_db
def test_U036_BB_04(event, c1, mocker):
    table = flat_table(event, data=event.submissions.none(), independent_categories=[c1])
    review = mocker.patch(f"{MOD}.Review")
    table._load_all_scores()
    assert table._scores_cache == {}
    review.objects.filter.assert_not_called()
