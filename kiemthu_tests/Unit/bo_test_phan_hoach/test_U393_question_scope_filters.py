# U393 (question_scope_filters) — Bộ test Phân hoạch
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


@pytest.mark.django_db
def test_U393_BB_01():
    event = EventFactory(feature_flags={"use_tracks": True})
    t1, t2 = TrackFactory(event=event), TrackFactory(event=event)
    filters, track = _track_filter(event)
    assert [f.name for f in filters] == ["role", "track", "submission_type"]
    assert [c.value for c in filters[0].get_choices()] == ["accepted", "confirmed"]
    assert set(track.get_queryset()) == {t1, t2}


@pytest.mark.django_db
def test_U393_BB_02():
    _, track = _track_filter(EventFactory())
    assert list(track.get_queryset()) == []
