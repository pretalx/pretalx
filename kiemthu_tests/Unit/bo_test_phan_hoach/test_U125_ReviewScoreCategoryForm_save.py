# U125 (ReviewScoreCategoryForm.save) — Bộ test Phân hoạch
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
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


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
