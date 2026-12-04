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


# ---- U286 SubmissionValuesMixin._anonymisable ----

@pytest.mark.django_db
def test_U286_BB_01(event):
    sub = SubmissionFactory(
        event=event, title="Real", anonymised={"_anonymised": True, "title": "Anon"}
    )
    table = flat_table(event, can_view_speakers=False)
    assert table._anonymisable(sub, "title") == "Anon"


@pytest.mark.django_db
def test_U286_BB_02(event):
    sub = SubmissionFactory(event=event, title="Real")
    table = flat_table(event, can_view_speakers=True)
    assert table._anonymisable(sub, "title") == "Real"


@pytest.mark.django_db
def test_U286_BB_03(event):
    sub = SubmissionFactory(event=event)
    table = flat_table(event, can_view_speakers=True)
    with pytest.raises(AttributeError):
        table._anonymisable(sub, "not_exist")


# ---- U246 get_filter_options ----

@pytest.mark.django_db
def test_U246_BB_01(event, make_reviewer):
    phase = event.active_review_phase
    phase.can_see_speaker_names = True
    phase.save()
    track = TrackFactory(event=event, name="Track1")
    user = make_reviewer(tracks=[track])
    options = SubmissionTable.get_filter_options(event, user)
    assert options["limit_tracks"] == user.get_reviewer_tracks(event)
    assert track.pk in options["limit_tracks"]
    assert options["can_view_speakers"] is True
    for key in SubmissionTable.filter_options:
        assert key in options


@pytest.mark.django_db
def test_U246_BB_02(event, make_reviewer, mocker):
    user = make_reviewer(can_change_submissions=True)
    mock_perms(mocker, user, {})
    options = SubmissionTable.get_filter_options(event, user)
    assert "limit_tracks" not in options
    assert options["can_view_speakers"] is False


@pytest.mark.django_db
def test_U246_BB_03(event):
    options = SubmissionTable.get_filter_options(event, None)
    assert options["can_view_speakers"] is False
    assert "limit_tracks" not in options


@pytest.mark.django_db
def test_U246_BB_04(event, mocker):
    user = User()
    has_perm = mocker.patch.object(user, "has_perm")
    options = SubmissionTable.get_filter_options(event, user)
    assert options["can_view_speakers"] is False
    assert "limit_tracks" not in options
    has_perm.assert_not_called()


# ---- U367 ReviewTable._raw_score ----

@pytest.mark.django_db
@pytest.mark.parametrize(
    "value, expected",
    [(None, None), (-1.04, Decimal("-1.0")), (0, Decimal("0.0")),
     (2.25, Decimal("2.2")), (2.249, Decimal("2.2")), (2.251, Decimal("2.3"))],
    ids=["U367-BB-01", "U367-BB-02", "U367-BB-04", "U367-BB-05", "U367-BB-06", "U367-BB-07"],
)
def test_raw_score(event, value, expected):
    result = flat_table(event)._raw_score(value)
    assert result == expected
    if expected is not None:
        assert str(result) == str(expected)


@pytest.mark.django_db
def test_U367_BB_03(event):
    with pytest.raises(ValueError, match="Unknown format code 'f'"):
        flat_table(event)._raw_score("abc")


# ---- U006 ReviewTable.__init__ ----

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


@pytest.mark.django_db
@pytest.mark.parametrize("count", [0, 2], ids=["U006-BB-08", "U006-BB-10"])
def test_independent_columns(event, orga_user, count):
    cats = [ReviewScoreCategoryFactory(event=event, is_independent=True) for __ in range(count)]
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user, independent_categories=cats
    )
    names = [n for n, __ in table.columns.items() if n.startswith("independent_score_")]
    assert names == [f"independent_score_{c.pk}" for c in cats]


@pytest.mark.django_db
@pytest.mark.parametrize("submitted, expected", [(0, False), (1, True)], ids=["U006-BB-09", "U006-BB-11"])
def test_can_accept_submissions(event, orga_user, mocker, submitted, expected):
    if submitted:
        SubmissionFactory(event=event, state=SubmissionStates.SUBMITTED)
    mock_perms(mocker, orga_user, {"submission.accept_or_reject_submission": True})
    table = ReviewTable(
        event.submissions.all(), event=event, user=orga_user, can_accept_submissions=None
    )
    assert table.can_accept_submissions is expected
    assert ("actions" in [n for n, __ in table.columns.items()]) is expected


# ---- U247 get_can_see_all_reviews ----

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


# ---- U036 ReviewTable._load_all_scores ----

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


@pytest.mark.django_db
@pytest.mark.parametrize(
    "method, values, expected",
    [("mean", [3], 3.0), ("mean", [Decimal("2.25")], 2.2),
     ("median", [1, 2], 1.5), ("mean", [Decimal("2.26")], 2.3)],
    ids=["U036-BB-05", "U036-BB-06", "U036-BB-07", "U036-BB-08"],
)
def test_load_scores_rounding(event, s1, c1, method, values, expected):
    for v in values:
        add_review(s1, {c1: v})
    table = score_table(event, s1, [c1], aggregate_method=method)
    table._load_all_scores()
    assert table._scores_cache[s1.pk][c1.pk] == expected
