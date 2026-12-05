# U392 (propagate_default_duration) — Bộ test Biên
import datetime as dt
import pytest
from pretalx.submission.domain import submission_type as module
from pretalx.submission.domain.submission import update_duration
from tests.factories import SubmissionFactory, SubmissionTypeFactory, TalkSlotFactory
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _sub_with_slot(st, duration, minutes):
    sub = SubmissionFactory(event=st.event, submission_type=st, duration=duration)
    start = st.event.datetime_from.replace(hour=10, minute=0)
    slot = TalkSlotFactory(submission=sub, start=start, end=start + dt.timedelta(minutes=minutes))
    return sub, slot, start

@pytest.fixture
def spy(mocker):
    return mocker.patch.object(module, "update_duration", wraps=update_duration)

@pytest.fixture
def st(event):
    return SubmissionTypeFactory(event=event, default_duration=60)


@pytest.mark.django_db
@pytest.mark.parametrize('duration', [45], ids=['U392-BB-03'])
def test_propagate_default_duration_not_null(st, spy, duration):
    s2, slot, start = _sub_with_slot(st, duration, duration)
    module.propagate_default_duration(st)
    spy.assert_not_called()
    slot.refresh_from_db()
    assert (slot.start, slot.end) == (start, start + dt.timedelta(minutes=duration))
