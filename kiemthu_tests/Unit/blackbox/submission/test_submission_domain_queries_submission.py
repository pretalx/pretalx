import pytest

from pretalx.submission.domain.queries.submission import (
    search_submissions,
    submission_state_facets,
    talks_for_event,
)
from tests.factories import SpeakerFactory, SubmissionFactory, UserFactory
from tests.utils import make_published_schedule


@pytest.mark.django_db
def test_U220_BB_01(event):
    SubmissionFactory(event=event, title="Django tips")
    SubmissionFactory(event=event, code="ABCDEF")
    s3 = SubmissionFactory(event=event, title="Other")
    s3.speakers.add(SpeakerFactory(event=event, user=UserFactory(name="Alice")))
    qs = event.submissions.all()
    assert set(search_submissions(qs, "alice", can_view_speakers=True)) == {s3}


@pytest.mark.django_db
def test_U220_BB_02(event):
    s4 = SubmissionFactory(event=event, title="Talk", abstract="All about kubernetes")
    qs = event.submissions.all()
    result = search_submissions(qs, "kubernetes", can_view_speakers=False, fulltext=True)
    assert set(result) == {s4}


@pytest.mark.django_db
def test_U220_BB_03(event):
    s5 = SubmissionFactory(
        event=event,
        title="Secret X",
        anonymised={"_anonymised": True, "title": "Redacted"},
    )
    qs = event.submissions.all()
    assert s5 not in search_submissions(qs, "Secret", can_view_speakers=False)
    assert set(search_submissions(qs, "Redacted", can_view_speakers=False)) == {s5}


@pytest.mark.django_db
def test_U220_BB_04(event):
    for _ in range(3):
        SubmissionFactory(event=event)
    qs = event.submissions.all()
    for query in ("", None):
        assert search_submissions(qs, query, can_view_speakers=True) is qs
    assert qs.count() == 3


@pytest.mark.django_db
def test_U390_BB_01(event):
    [s1] = make_published_schedule(event, 1)
    SubmissionFactory(event=event, state="confirmed")
    event.refresh_from_db()
    assert list(talks_for_event(event)) == [s1]


@pytest.mark.django_db
def test_U390_BB_02(event):
    SubmissionFactory(event=event)
    assert list(talks_for_event(event)) == []


@pytest.fixture
def facets_event(event):
    SubmissionFactory(event=event, state="submitted", pending_state="accepted")
    SubmissionFactory(event=event, state="submitted")
    SubmissionFactory(event=event, state="rejected")
    return event


@pytest.mark.django_db
@pytest.mark.parametrize(
    "usable_states, expected",
    [
        (None, {"submitted": 2, "rejected": 1, "pending_state__accepted": 1}),
        ([], {"submitted": 2, "rejected": 1, "pending_state__accepted": 1}),
        (["rejected"], {"rejected": 1}),
    ],
    ids=["U305-BB-01", "U305-BB-03", "U305-BB-04"],
)
def test_submission_state_facets(facets_event, usable_states, expected):
    assert submission_state_facets(facets_event, usable_states=usable_states) == expected


@pytest.mark.django_db
def test_U305_BB_02(event):
    SubmissionFactory(event=event, state="submitted")
    SubmissionFactory(event=event, state="submitted")
    SubmissionFactory(event=event, state="rejected")
    result = submission_state_facets(event, usable_states=["submitted", "rejected"])
    assert result == {"submitted": 2, "rejected": 1}
