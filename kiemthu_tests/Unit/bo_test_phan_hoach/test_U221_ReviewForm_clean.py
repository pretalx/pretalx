# U221 (ReviewForm.clean) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('second', [None], ids=['U221-BB-04'])
def test_review_clean_no_score(review_setup, second):
    event, c1, c2, *_ = review_setup
    form = run_review_clean(event, [c1, c2], True, ["", second])
    assert NEED in form._errors["__all__"]
    if second == "-":
        assert form.cleaned_data[f"score_{c2.id}"] == ""
