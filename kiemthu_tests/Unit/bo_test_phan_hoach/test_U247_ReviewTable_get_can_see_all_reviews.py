# U247 (ReviewTable.get_can_see_all_reviews) — Bộ test Phân hoạch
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
def test_U247_BB_01(event, orga_user):
    assert ReviewTable.get_can_see_all_reviews(event, orga_user) is True


@pytest.mark.django_db
def test_U247_BB_02(event, make_reviewer):
    phase = event.active_review_phase
    phase.can_see_other_reviews = "never"
    phase.save()
    assert ReviewTable.get_can_see_all_reviews(event, make_reviewer()) is False


@pytest.mark.django_db
def test_U247_BB_03(orga_user):
    assert ReviewTable.get_can_see_all_reviews(None, orga_user) is False


@pytest.mark.django_db
def test_U247_BB_04(event):
    assert ReviewTable.get_can_see_all_reviews(event, None) is False


@pytest.mark.django_db
def test_U247_BB_05(event, mocker):
    user = User()
    has_perm = mocker.patch.object(user, "has_perm")
    assert ReviewTable.get_can_see_all_reviews(event, user) is False
    has_perm.assert_not_called()
