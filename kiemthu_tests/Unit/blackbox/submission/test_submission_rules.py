import pytest
from django.contrib.auth.models import AnonymousUser

from pretalx.submission.rules import (
    can_be_removed,
    can_view_reviewer_names,
    reviewer_can_create_tags,
)
from tests.factories import SubmissionFactory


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


@pytest.mark.django_db
@pytest.mark.parametrize(
    "phase, expected",
    [({}, False), ({"can_see_reviewer_names": True}, True), ({"can_see_reviewer_names": False}, False)],
    ids=["U400-BB-01", "U400-BB-02", "U400-BB-03"],
)
def test_can_view_reviewer_names(phase, expected):
    assert can_view_reviewer_names(AnonymousUser(), _submission(**phase)) is expected
