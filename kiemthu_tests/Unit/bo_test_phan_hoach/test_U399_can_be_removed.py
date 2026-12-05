# U399 (can_be_removed) — Bộ test Phân hoạch
import pytest
from django.contrib.auth.models import AnonymousUser
from pretalx.submission.rules import (
    can_be_removed,
    can_view_reviewer_names,
    reviewer_can_create_tags,
)
from tests.factories import SubmissionFactory
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _submission(**phase):
    sub = SubmissionFactory()
    if phase:
        sub.event.active_review_phase.__dict__.update(phase)
    else:
        sub.event.review_phases.update(is_active=False)
    return sub


@pytest.mark.django_db
@pytest.mark.parametrize(
    "state, expected",
    [("submitted", True), ("draft", False)],
    ids=["U399-BB-01", "U399-BB-02"],
)
def test_can_be_removed(state, expected):
    assert can_be_removed(AnonymousUser(), SubmissionFactory(state=state)) is expected


def test_U399_BB_03():
    assert not can_be_removed(AnonymousUser(), None)
