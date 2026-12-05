# U394 (ResourcesFilter.filter) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import FilterContext
from pretalx.submission.interfaces.filters import (
    ANSWERED,
    UNANSWERED,
    QuestionAnswerFilter,
    ResourcesFilter,
    _locale_choices,
    question_scope_filters,
)
from pretalx.submission.models import Submission
from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ResourceFactory,
    SubmissionFactory,
    TrackFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _qs(event):
    return Submission.all_objects.filter(event=event)

@pytest.fixture
def string_q(db):
    q = QuestionFactory(variant="string")
    s1, s2, s3, s4 = (SubmissionFactory(event=q.event) for _ in range(4))
    AnswerFactory(question=q, submission=s1, answer="yes")
    AnswerFactory(question=q, submission=s2, answer="")
    AnswerFactory(question=q, submission=s4, answer="no")
    return q, (s1, s2, s3, s4)

def _track_filter(event):
    filters = question_scope_filters(FilterContext(event=event))
    track = filters[1]
    track.context = FilterContext(event=event)
    return filters, track

@pytest.fixture
def resources(db):
    event = EventFactory()
    s1, s2, s3 = (SubmissionFactory(event=event) for _ in range(3))
    ResourceFactory(submission=s1, link="https://example.com")
    ResourceFactory(submission=s2, link="")
    return event, s1, s2, s3

def _bound(event):
    return SimpleNamespace(event=event, context=FilterContext(event=event))

def _locale_event(locales, subs):
    event = EventFactory()
    event.locales = event.content_locales = locales
    event.save()
    for loc in subs:
        SubmissionFactory(event=event, content_locale=loc)
    return event


@pytest.mark.parametrize(
    "value, expected",
    [(True, {1}), (False, {2})],
    ids=["U394-BB-01", "U394-BB-02"],
)
def test_resources_filter(resources, value, expected):
    event, *subs = resources
    qs = _qs(event).filter(pk__in=[subs[0].pk, subs[1].pk])
    assert set(ResourcesFilter(name="r").filter(qs, value)) == {subs[i - 1] for i in expected}


def test_U394_BB_03(resources):
    event, s1, _, s3 = resources
    qs = _qs(event).filter(pk__in=[s1.pk, s3.pk])
    assert set(ResourcesFilter(name="r").filter(qs, False)) == {s3}
