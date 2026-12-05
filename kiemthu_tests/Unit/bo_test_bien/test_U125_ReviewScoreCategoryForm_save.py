# U125 (ReviewScoreCategoryForm.save) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('old, new_value, label', [(1, 0, 'zero'), (2, 1, 'one')], ids=['U125-BB-04', 'U125-BB-06'])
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
