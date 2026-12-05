# U367 (ReviewTable._raw_score) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('value, expected', [(None, None), (-1.04, Decimal('-1.0'))], ids=['U367-BB-01', 'U367-BB-02'])
def test_raw_score(event, value, expected):
    result = flat_table(event)._raw_score(value)
    assert result == expected
    if expected is not None:
        assert str(result) == str(expected)


@pytest.mark.django_db
def test_U367_BB_03(event):
    with pytest.raises(ValueError, match="Unknown format code 'f'"):
        flat_table(event)._raw_score("abc")
