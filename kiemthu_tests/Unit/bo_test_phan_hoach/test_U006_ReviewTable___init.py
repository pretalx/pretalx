# U006 (ReviewTable.__init__) — Bộ test Phân hoạch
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
def test_U006_BB_01(event, orga_user):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=True)
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user, aggregate_method="median",
        can_see_all_reviews=True, is_reviewer=True, can_view_speakers=True,
        can_accept_submissions=True, independent_categories=[c1],
    )
    assert "mean_score" in table.exclude and "median_score" not in table.exclude
    assert "user_score" not in table.exclude and "speakers" not in table.exclude
    col = table.columns[f"independent_score_{c1.pk}"]
    assert str(col.verbose_name) == str(c1.name)
    actions = table.base_columns.get("actions") or table.columns["actions"].column
    assert actions.template_name == "orga/tables/columns/review_actions.html"
    assert actions.orderable is False
    assert actions.exclude_from_export is True
    assert "tags" in table.exclude
    assert table.request_user is orga_user


@pytest.mark.django_db
def test_U006_BB_02(event, orga_user):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=True, active=True)
    ReviewScoreCategoryFactory(event=event, is_independent=True, active=False)
    ReviewScoreCategoryFactory(event=event, is_independent=False)
    TagFactory(event=event)
    r = UserFactory()
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user, aggregate_method="mean",
        can_see_all_reviews=None, is_reviewer=False, can_view_speakers=False,
        can_accept_submissions=False, independent_categories=None,
        for_export=True, request_user=r,
    )
    assert table.can_see_all_reviews is True
    assert "median_score" in table.exclude and "mean_score" not in table.exclude
    assert "user_score" in table.exclude and "speakers" in table.exclude
    assert "actions" not in [name for name, __ in table.columns.items()]
    assert table.independent_categories == [c1]
    assert "tags" not in table.exclude
    assert table.request_user is r


@pytest.mark.django_db
def test_U006_BB_03(event, mocker):
    event.review_settings["aggregate_method"] = "median"
    TagFactory(event=event)
    u = UserFactory()
    sub = SubmissionFactory(event=event, state=SubmissionStates.SUBMITTED)
    ReviewFactory(submission=sub, user=u)
    mock_perms(mocker, u, {
        "submission.create_review": False,
        "person.reviewer_list_speakerprofile": True,
        "submission.accept_or_reject_submission": True,
    })
    fs = mocker.Mock()
    fs.is_set.return_value = True
    table = ReviewTable(
        event.submissions.all(), event=event, user=u, can_see_all_reviews=False, filterset=fs
    )
    assert table.aggregate_method == "median"
    assert "median_score" in table.exclude and "mean_score" in table.exclude
    assert table.is_reviewer is True and "user_score" not in table.exclude
    assert table.can_view_speakers is True and "speakers" not in table.exclude
    assert table.can_accept_submissions is True
    assert "actions" in [name for name, __ in table.columns.items()]
    assert "tags" not in table.exclude


@pytest.mark.django_db
def test_U006_BB_04(orga_user):
    table = ReviewTable([], event=None, user=orga_user)
    assert table.aggregate_method == "mean"
    assert table.can_see_all_reviews is False
    assert table.is_reviewer is False
    assert table.can_view_speakers is False
    assert table.can_accept_submissions is False
    assert table.independent_categories == []


@pytest.mark.django_db
def test_U006_BB_05(event):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=True, active=True)
    table = ReviewTable(event.submissions.all(), event=event, user=None)
    assert not table.can_see_all_reviews
    assert not table.is_reviewer
    assert not table.can_view_speakers
    assert not table.can_accept_submissions
    assert table.request_user is None
    assert table.independent_categories == [c1]


@pytest.mark.django_db
def test_U006_BB_06(event, mocker):
    user = User()
    has_perm = mocker.patch.object(user, "has_perm")
    table = ReviewTable(event.submissions.all(), event=event, user=user)
    assert not table.is_reviewer
    assert not table.can_view_speakers
    assert not table.can_accept_submissions
    has_perm.assert_not_called()


@pytest.mark.django_db
def test_U006_BB_07(event, orga_user):
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user,
        aggregate_method="foo", can_see_all_reviews=True,
    )
    assert "median_score" in table.exclude
    assert table.aggregate_method == "foo"
