# U400 (can_view_reviewer_names) — Bộ test Phân hoạch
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
    "phase, expected",
    [({}, False), ({"can_see_reviewer_names": True}, True), ({"can_see_reviewer_names": False}, False)],
    ids=["U400-BB-01", "U400-BB-02", "U400-BB-03"],
)
def test_can_view_reviewer_names(phase, expected):
    assert can_view_reviewer_names(AnonymousUser(), _submission(**phase)) is expected
