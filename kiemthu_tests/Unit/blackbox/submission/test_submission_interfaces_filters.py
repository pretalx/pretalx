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


@pytest.mark.parametrize(
    "value, expected",
    [(["no", UNANSWERED], {2, 3}), ([ANSWERED], {0, 3}), ([], {0, 1, 2, 3})],
    ids=["U123-BB-01", "U123-BB-02", "U123-BB-04"],
)
def test_question_answer_filter_string(string_q, value, expected):
    q, subs = string_q
    result = set(QuestionAnswerFilter(question=q).filter(_qs(q.event), value))
    assert result == {subs[i] for i in expected}


@pytest.mark.django_db
def test_U123_BB_03():
    q = QuestionFactory(variant="choices")
    o1, o2 = AnswerOptionFactory(question=q), AnswerOptionFactory(question=q)
    s1, s2, _ = (SubmissionFactory(event=q.event) for _ in range(3))
    AnswerFactory(question=q, submission=s1).options.add(o1)
    AnswerFactory(question=q, submission=s2).options.add(o2)
    assert set(QuestionAnswerFilter(question=q).filter(_qs(q.event), [str(o1.pk)])) == {s1}


def _track_filter(event):
    filters = question_scope_filters(FilterContext(event=event))
    track = filters[1]
    track.context = FilterContext(event=event)
    return filters, track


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


@pytest.fixture
def resources(db):
    event = EventFactory()
    s1, s2, s3 = (SubmissionFactory(event=event) for _ in range(3))
    ResourceFactory(submission=s1, link="https://example.com")
    ResourceFactory(submission=s2, link="")
    return event, s1, s2, s3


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
def test_U395_BB_01():
    choices = _locale_choices(_bound(_locale_event(["en", "de"], ["en", "en", "en", "de"])))
    assert [(c.value, c.label, c.count) for c in choices] == [("en", "English", 3), ("de", "Deutsch", 1)]


@pytest.mark.django_db
def test_U395_BB_02():
    choices = _locale_choices(_bound(_locale_event(["en"], [])))
    assert [(c.value, c.count) for c in choices] == [("en", 0)]


@pytest.mark.django_db
@pytest.mark.parametrize(
    "subs, expected",
    [(["en"], {"en": 1, "de": 0}), (["de"], {"en": 0, "de": 1})],
    ids=["U395-BB-03", "U395-BB-04"],
)
def test_locale_choices_counts(subs, expected):
    choices = _locale_choices(_bound(_locale_event(["en", "de"], subs)))
    assert {c.value: c.count for c in choices} == expected
