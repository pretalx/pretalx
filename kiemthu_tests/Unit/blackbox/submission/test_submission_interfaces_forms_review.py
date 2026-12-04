from decimal import Decimal

import pytest
from django.forms.utils import ErrorDict

from pretalx.submission.interfaces.forms.review import (
    ReviewForm,
    ReviewScoreCategoryForm,
)
from pretalx.submission.models import ReviewScore
from tests.factories import (
    EventFactory,
    ReviewScoreCategoryFactory,
    ReviewScoreFactory,
    UserFactory,
)

DUP = "A score cannot be used twice in the same review category."


@pytest.fixture
def category(db):
    event = EventFactory()
    return ReviewScoreCategoryFactory(event=event, name="Cat")


def make_scores(category, *values):
    return [
        ReviewScoreFactory(category=category, value=v, label=f"l{v}") for v in values
    ]


def cat_form(category, data, new=None):
    """data keys: value_<x>/label_<x>; x = score object or a new label id."""
    payload = {"cat-name_0": "Cat", "cat-weight": "1", "cat-active": "on"}
    if new:
        payload["cat-new_scores"] = ",".join(new)
    for (kind, key), value in data.items():
        sid = key if isinstance(key, str) else key.id
        payload[f"cat-{kind}_{sid}"] = "" if value is None else str(value)
    return ReviewScoreCategoryForm(
        data=payload, instance=category, event=category.event, prefix="cat"
    )


# ---- ReviewScoreCategoryForm.clean (U084) ----


def test_U084_BB_01(category):
    s1, s2 = make_scores(category, 5, 6)
    form = cat_form(
        category,
        {("value", s1): 0, ("value", s2): 1, ("value", "n1"): 2, ("label", "n1"): "Good"},
        new=["n1"],
    )
    assert form.is_valid(), form.errors


def test_U084_BB_02(category):
    s1, s2 = make_scores(category, 5, 6)
    form = cat_form(
        category,
        {("value", s1): 1, ("value", s2): None, ("value", "n1"): 1, ("label", "n1"): ""},
        new=["n1"],
    )
    assert form.is_valid(), form.errors


@pytest.mark.parametrize("val", [1, 2], ids=["U084-BB-03", "U084-BB-05"])
def test_clean_duplicate_existing(category, val):
    s1, s2 = make_scores(category, 5, 6)
    form = cat_form(category, {("value", s1): val, ("value", s2): val})
    assert form.is_valid() is False
    assert DUP in form.errors[f"value_{s1.id}"]
    assert DUP in form.errors[f"value_{s2.id}"]
    assert DUP in form.non_field_errors()


def test_U084_BB_04(category):
    (s1,) = make_scores(category, 5)
    form = cat_form(
        category,
        {("value", s1): 2, ("value", "n1"): 2, ("label", "n1"): "Good"},
        new=["n1"],
    )
    assert form.is_valid() is False
    assert DUP in form.errors[f"value_{s1.id}"]
    assert DUP in form.errors["value_n1"]


def test_U084_BB_06(category):
    s1, s2 = make_scores(category, 5, 6)
    form = cat_form(category, {("value", s1): 1, ("value", s2): 2})
    assert form.is_valid(), form.errors


# ---- ReviewScoreCategoryForm.save (U125) ----


def test_U125_BB_01(category):
    (s1,) = make_scores(category, 1)
    form = cat_form(
        category,
        {("value", s1): 3, ("label", s1): "great", ("value", "n1"): 5, ("label", "n1"): "top"},
        new=["n1"],
    )
    assert form.is_valid(), form.errors
    result = form.save()
    s1.refresh_from_db()
    assert (s1.value, s1.label) == (3, "great")
    assert result == category
    assert category.scores.filter(value=5, label="top").exists()


def test_U125_BB_02(category):
    (s1,) = make_scores(category, 1)
    form = cat_form(
        category,
        {("value", s1): None, ("value", "n1"): 5, ("label", "n1"): ""},
        new=["n1"],
    )
    assert form.is_valid(), form.errors
    form.save()
    assert not ReviewScore.objects.filter(pk=s1.pk).exists()
    assert category.scores.count() == 0


def test_U125_BB_03(category, mocker):
    (s1,) = make_scores(category, 1)
    form = cat_form(
        category,
        {("value", s1): 1, ("label", s1): s1.label, ("value", "n1"): None, ("label", "n1"): "x"},
        new=["n1"],
    )
    # value_n1=None theo bảng: bỏ ràng buộc required để form tới được save()
    form.fields["value_n1"].required = False
    assert form.is_valid(), form.errors
    spy = mocker.spy(ReviewScore, "save")
    form.save()
    spy.assert_not_called()
    assert list(category.scores.all()) == [s1]


@pytest.mark.parametrize(
    "old, new_value, label",
    [(1, 0, "zero"), (2, 1, "one")],
    ids=["U125-BB-04", "U125-BB-06"],
)
def test_save_update_existing(category, old, new_value, label):
    (s1,) = make_scores(category, old)
    form = cat_form(category, {("value", s1): new_value, ("label", s1): label})
    assert form.is_valid(), form.errors
    form.save()
    s1.refresh_from_db()
    assert (s1.value, s1.label) == (Decimal(new_value), label)


def test_U125_BB_05(category):
    form = cat_form(
        category, {("value", "n1"): 0, ("label", "n1"): "zero"}, new=["n1"]
    )
    assert form.is_valid(), form.errors
    form.save()
    assert category.scores.filter(value=0, label="zero").exists()


# ---- ReviewForm.clean (U221) ----

NEED = "Please provide at least one review score!"


@pytest.fixture
def review_setup(db):
    event = EventFactory()
    event.score_categories.all().delete()
    c1 = ReviewScoreCategoryFactory(event=event, name="C1")
    c2 = ReviewScoreCategoryFactory(event=event, name="C2")
    s1 = ReviewScoreFactory(category=c1, value=1)
    s2 = ReviewScoreFactory(category=c2, value=2)
    return event, c1, c2, s1, s2


def run_review_clean(event, categories, mandatory, values):
    event.review_settings["score_mandatory"] = mandatory
    form = ReviewForm(event, UserFactory(), categories=categories)
    form.cleaned_data = {f"score_{c.id}": v for c, v in zip(categories, values)}
    form._errors = ErrorDict()
    form.clean()
    return form


def test_U221_BB_01(review_setup):
    event, c1, _, s1, _ = review_setup
    form = run_review_clean(event, [c1], True, [str(s1.id)])
    assert not form._errors


def test_U221_BB_02(review_setup):
    event, c1, c2, *_ = review_setup
    form = run_review_clean(event, [c1, c2], False, ["", None])
    assert not form._errors


def test_U221_BB_03(review_setup):
    event, c1, *_ = review_setup
    form = run_review_clean(event, [c1], False, ["-"])
    assert form.cleaned_data[f"score_{c1.id}"] == ""
    assert not form._errors


@pytest.mark.parametrize("second", [None, "-"], ids=["U221-BB-04", "U221-BB-05"])
def test_review_clean_no_score(review_setup, second):
    event, c1, c2, *_ = review_setup
    form = run_review_clean(event, [c1, c2], True, ["", second])
    assert NEED in form._errors["__all__"]
    if second == "-":
        assert form.cleaned_data[f"score_{c2.id}"] == ""


@pytest.mark.parametrize("both", [False, True], ids=["U221-BB-06", "U221-BB-07"])
def test_review_clean_with_scores(review_setup, both):
    event, c1, c2, s1, s2 = review_setup
    values = [str(s2.id), str(s1.id) if both else ""]
    form = run_review_clean(event, [c1, c2], True, values)
    assert not form._errors
