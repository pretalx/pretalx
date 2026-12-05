# U198 (Submission.active_resources) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.utils import timezone
from freezegun import freeze_time
from pretalx.submission.models import Submission
from tests.factories import (
    EventFactory,
    ResourceFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TrackFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


T = "2026-12-01 12:00:00"

DAY = dt.timedelta(days=1)

SEC = dt.timedelta(seconds=1)

def _sub(state="draft", deadline=None, flag=True, **kwargs):
    event = EventFactory(feature_flags={"speakers_can_edit_submissions": flag})
    event.cfp.deadline = deadline
    event.cfp.save()
    return SubmissionFactory(event=event, state=state, **kwargs)

def _code(sub, valid_until):
    sub.access_code = SubmitterAccessCodeFactory(event=sub.event, valid_until=valid_until)
    return sub


@pytest.mark.django_db
@pytest.mark.parametrize('specs, expected', [([('R1', 'https://b.org', None)], ['R1']), ([('R2', '', 'slides.pdf')], ['R2']), ([('R3', '', 'None')], []), ([('R1', 'https://b.org', None), ('R4', 'https://a.org', None)], ['R4', 'R1'])], ids=['U198-BB-01', 'U198-BB-02', 'U198-BB-03', 'U198-BB-04'])
def test_active_resources(specs, expected):
    sub = SubmissionFactory()
    names = {
        ResourceFactory(submission=sub, link=link, resource=file).pk: name
        for name, link, file in specs
    }
    assert [names[r.pk] for r in sub.active_resources] == expected
