# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import datetime as dt

import pytest

from pretalx.schedule.interfaces.forms import QuickScheduleForm, SlotEditorForm
from tests.factories import RoomFactory, SubmissionFactory, TalkSlotFactory

pytestmark = [pytest.mark.unit, pytest.mark.django_db]


def test_quick_schedule_form_init(event):
    room = RoomFactory(event=event)
    RoomFactory()  # room on another event, should not appear
    RoomFactory(event=event, hidden=True)  # hidden room, should not appear
    scheduled = TalkSlotFactory(submission=SubmissionFactory(event=event), room=room)
    unscheduled = TalkSlotFactory(
        submission=SubmissionFactory(event=event), room=None, start=None, end=None
    )

    scheduled_form = QuickScheduleForm(event=event, instance=scheduled)
    unscheduled_form = QuickScheduleForm(event=event, instance=unscheduled)

    assert list(scheduled_form.fields["room"].queryset) == [room]
    assert scheduled_form.fields["start_date"].initial == scheduled.start.date()
    assert scheduled_form.fields["start_time"].initial == scheduled.start.time()
    assert unscheduled_form.fields["start_date"].initial == event.date_from
    assert unscheduled_form.fields["start_time"].initial is None


@pytest.mark.parametrize("explicit_duration", (45, None))
def test_quick_schedule_form_save_sets_start_and_end(event, explicit_duration):
    room = RoomFactory(event=event)
    submission = SubmissionFactory(event=event, duration=explicit_duration)
    expected_duration = explicit_duration or submission.submission_type.default_duration
    slot = TalkSlotFactory(submission=submission, room=room)
    start_date = event.date_from
    start_time = dt.time(10, 30)

    data = {
        "room": room.pk,
        "start_date": start_date.isoformat(),
        "start_time": start_time.strftime("%H:%M"),
    }
    form = QuickScheduleForm(event=event, instance=slot, data=data)
    assert form.is_valid(), form.errors
    saved_slot = form.save()

    expected_start = dt.datetime.combine(start_date, start_time, tzinfo=event.tz)
    expected_end = expected_start + dt.timedelta(minutes=expected_duration)
    assert saved_slot.start == expected_start
    assert saved_slot.end == expected_end


@pytest.mark.parametrize(
    "data",
    (
        {"start": "tomorrow"},
        {"start": 12},
        {"start": "0999-12-31T10:00:00+00:00"},
        {"end": "5001-01-01T10:00:00+00:00"},
        {"duration": "long"},
        {"duration": [45]},
        {"duration": float("inf")},
        {"duration": -1},
        {"duration": 2**31},
        {"room": "abc"},
        {"room": [1]},
        {"room": True},
        {"room": float("inf")},
        {"title": [1]},
        {"title": {"en": 1}},
    ),
)
def test_slot_editor_form_rejects_malformed_data(event, data):
    form = SlotEditorForm(data=data, event=event)

    assert not form.is_valid()
    assert list(form.errors) == list(data)


def test_slot_editor_form_accepts_editor_payload(event):
    room = RoomFactory(event=event)
    data = {
        "start": "2024-01-01T10:00:00+00:00",
        "end": None,
        "duration": 0,
        "room": {"id": room.pk},
        "title": {"en": "Coffee"},
    }

    form = SlotEditorForm(data=data, event=event)

    assert form.is_valid(), form.errors
    assert form.cleaned_data == {
        "start": dt.datetime(2024, 1, 1, 10, tzinfo=dt.UTC),
        "end": None,
        "duration": 0,
        "room": room,
        "title": {"en": "Coffee"},
    }
