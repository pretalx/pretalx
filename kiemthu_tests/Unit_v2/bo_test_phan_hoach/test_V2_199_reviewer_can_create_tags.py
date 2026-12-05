# U398 (reviewer_can_create_tags) — Bộ test Phân hoạch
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
    [({}, False), ({"can_tag_submissions": "create_tags"}, True), ({"can_tag_submissions": "use_tags"}, False)],
    ids=["U398-BB-01", "U398-BB-02", "U398-BB-03"],
)
def test_reviewer_can_create_tags(phase, expected):
    assert reviewer_can_create_tags(AnonymousUser(), _submission(**phase)) is expected
