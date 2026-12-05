# U308 (ReviewScoreCategory.clean) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.models import ReviewScoreCategory
from tests.factories import EventFactory, ReviewScoreCategoryFactory
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.fixture
def event(db):
    event = EventFactory()
    event.score_categories.all().delete()
    return event


def test_U308_BB_01(event):
    cat = ReviewScoreCategoryFactory(event=event, is_independent=False)
    cat.clean()


def test_U308_BB_02(event):
    ReviewScoreCategory(event=event, name="New", is_independent=True).clean()


def test_U308_BB_03(event):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=False)
    ReviewScoreCategoryFactory(event=event, is_independent=False)
    c1.is_independent = True
    c1.clean()


def test_U308_BB_04(event):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=False)
    c1.is_independent = True
    with pytest.raises(ValidationError) as exc:
        c1.clean()
    assert exc.value.messages == ["You need to keep at least one non-independent score category!"]
