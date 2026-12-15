# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import datetime as dt

import pytest
from django.utils.timezone import now as tz_now
from django_scopes import scope

from pretalx.schedule.domain.release import freeze_schedule
from pretalx.schedule.interfaces.widget import build_widget_data
from pretalx.schedule.models.slot import SlotType
from pretalx.submission.models import SubmissionStates
from tests.factories import (
    AttendeeSignupFactory,
    EventFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    TagFactory,
    TalkSlotFactory,
    TrackFactory,
)
from tests.utils import refresh

pytestmark = [pytest.mark.unit, pytest.mark.django_db]


def test_build_widget_data_talk_with_track_and_speaker(event):
    track = TrackFactory(event=event)
    room = RoomFactory(event=event)
    speaker = SpeakerFactory(event=event)
    submission = SubmissionFactory(
        event=event,
        state=SubmissionStates.CONFIRMED,
        content_locale="de-formal",
        track=track,
    )
    submission.speakers.add(speaker)
    with scope(event=event):
        schedule = event.wip_schedule
    slot = TalkSlotFactory(
        submission=submission,
        schedule=schedule,
        room=room,
        start=event.datetime_from,
        end=event.datetime_from + dt.timedelta(hours=1),
        is_visible=True,
    )

    with scope(event=event):
        data = build_widget_data(schedule)
        future = build_widget_data(
            schedule, filter_updated=tz_now() + dt.timedelta(hours=1)
        )
        event.cfp.fields["do_not_record"] = {"visibility": "do_not_ask"}
        event.cfp.save()
        without_do_not_record = build_widget_data(schedule)
        event.feature_flags["use_tracks"] = False
        event.save()
        without_tracks = build_widget_data(schedule)
    room = refresh(room)

    assert data == {
        "version": None,
        "schedule_id": schedule.pk,
        "timezone": event.timezone,
        "event_start": event.date_from.isoformat(),
        "event_end": event.date_to.isoformat(),
        "show_content_locale": False,
        "talks": [
            {
                "code": submission.code,
                "id": slot.id,
                "title": submission.title,
                "abstract": submission.abstract,
                "speakers": [speaker.code],
                "track": track.id,
                "start": slot.local_start,
                "end": slot.local_end,
                "room": room.id,
                "duration": submission.get_duration(),
                "updated": slot.updated.isoformat(),
                "content_locale": "de-formal",
                "content_lang": "de",
                "do_not_record": False,
                "tags": [],
            }
        ],
        "tags": [],
        "tracks": [
            {
                "id": track.id,
                "name": track.name,
                "description": track.description,
                "color": track.color,
            }
        ],
        "rooms": [{"id": room.id, "name": room.name, "description": room.description}],
        "speakers": [
            {
                "code": speaker.code,
                "name": speaker.get_display_name(),
                "avatar": None,
                "avatar_thumbnail_default": None,
                "avatar_thumbnail_tiny": None,
            }
        ],
    }
    assert future["talks"] == []
    assert "do_not_record" not in without_do_not_record["talks"][0]
    assert "track" not in without_tracks["talks"][0]
    assert without_tracks["tracks"] == []


def test_build_widget_data_show_content_locale():
    event = EventFactory(content_locales=["en", "de"])
    event.cfp.fields["content_locale"] = {"visibility": "optional"}
    event.cfp.save()

    with scope(event=event):
        requested = build_widget_data(event.wip_schedule)
        event.cfp.fields["content_locale"] = {"visibility": "do_not_ask"}
        event.cfp.save()
        not_requested = build_widget_data(event.wip_schedule)

    assert requested["show_content_locale"] is True
    assert not_requested["show_content_locale"] is False


def test_build_widget_data_breaks_and_blockers(event):
    room = RoomFactory(event=event)
    with scope(event=event):
        schedule = event.wip_schedule
    start = event.datetime_from
    end = start + dt.timedelta(hours=1)
    break_slot = TalkSlotFactory(
        submission=None,
        schedule=schedule,
        room=room,
        slot_type=SlotType.BREAK,
        is_visible=True,
        description="Lunch",
        start=start,
        end=end,
    )
    blocker = TalkSlotFactory(
        submission=None,
        schedule=schedule,
        room=room,
        slot_type=SlotType.BLOCKER,
        is_visible=True,
        start=start,
        end=end,
    )

    with scope(event=event):
        default = build_widget_data(schedule)
        with_blockers = build_widget_data(schedule, include_blockers=True)

    assert default["talks"] == [
        {
            "id": break_slot.id,
            "title": "Lunch",
            "start": start,
            "end": break_slot.local_end,
            "room": room.id,
            "slot_type": SlotType.BREAK,
        }
    ]
    assert {(talk["id"], talk["slot_type"]) for talk in with_blockers["talks"]} == {
        (break_slot.id, SlotType.BREAK),
        (blocker.id, SlotType.BLOCKER),
    }


def test_build_widget_data_rooms_and_roomless_talks(event):
    room = RoomFactory(event=event)
    zero_duration_room = RoomFactory(event=event)
    unused = RoomFactory(event=event)
    RoomFactory(event=event, hidden=True)
    submission = SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED)
    roomless = SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED)
    zero_duration = SubmissionFactory(
        event=event, state=SubmissionStates.CONFIRMED, duration=0
    )
    with scope(event=event):
        schedule = event.wip_schedule
    for talk, talk_room, hours in ((submission, room, 0), (roomless, None, 1)):
        TalkSlotFactory(
            submission=talk,
            schedule=schedule,
            room=talk_room,
            start=event.datetime_from + dt.timedelta(hours=hours),
            end=event.datetime_from + dt.timedelta(hours=hours + 1),
            is_visible=True,
        )
    TalkSlotFactory(
        submission=zero_duration,
        schedule=schedule,
        room=zero_duration_room,
        start=None,
        end=None,
        is_visible=True,
    )

    with scope(event=event):
        data = build_widget_data(schedule)
        all_rooms = build_widget_data(schedule, all_rooms=True)["rooms"]
        freeze_schedule(schedule, "v1", notify_speakers=False)
        room.hidden = True
        room.save()
        released = build_widget_data(schedule)

    assert [(talk["code"], talk["room"]) for talk in data["talks"]] == [
        (submission.code, room.id),
        (roomless.code, None),
    ]
    assert [r["id"] for r in data["rooms"]] == [room.id, zero_duration_room.id]
    assert [r["id"] for r in all_rooms] == [room.id, zero_duration_room.id, unused.id]
    assert released["talks"][0]["room"] == room.id
    assert [r["id"] for r in released["rooms"]] == [room.id]


def test_build_widget_data_invisible_talks_and_public_tags(event):
    room = RoomFactory(event=event)
    beginner = TagFactory(event=event, tag="Beginner", color="#00ff00", is_public=True)
    advanced = TagFactory(event=event, tag="advanced", color="#0000ff", is_public=True)
    internal = TagFactory(event=event, tag="internal", is_public=False)
    hidden_only = TagFactory(event=event, tag="Hidden only", is_public=True)
    TagFactory(event=event, tag="Unused", is_public=True)
    tagged = SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED)
    tagged.tags.add(beginner, advanced, internal)
    untagged = SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED)
    untagged.tags.add(internal)
    invisible = SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED)
    invisible.tags.add(hidden_only, beginner)
    with scope(event=event):
        schedule = event.wip_schedule
    for submission, is_visible, hours in (
        (tagged, True, 0),
        (untagged, True, 1),
        (invisible, False, 2),
    ):
        TalkSlotFactory(
            submission=submission,
            schedule=schedule,
            room=room,
            start=event.datetime_from + dt.timedelta(hours=hours),
            end=event.datetime_from + dt.timedelta(hours=hours + 1),
            is_visible=is_visible,
        )

    with scope(event=event):
        data = build_widget_data(schedule)
        all_talks = build_widget_data(schedule, all_talks=True)

    assert [(talk["code"], talk["tags"]) for talk in data["talks"]] == [
        (tagged.code, [advanced.pk, beginner.pk]),
        (untagged.code, []),
    ]
    assert data["tags"] == [
        {"id": advanced.pk, "name": "advanced", "color": "#0000ff"},
        {"id": beginner.pk, "name": "Beginner", "color": "#00ff00"},
    ]
    assert [(talk["code"], talk["state"]) for talk in all_talks["talks"]] == [
        (tagged.code, tagged.state),
        (untagged.code, untagged.state),
        (invisible.code, invisible.state),
    ]
    assert [tag["id"] for tag in all_talks["tags"]] == [
        advanced.pk,
        beginner.pk,
        hidden_only.pk,
    ]


def test_build_widget_data_signup_status():
    event = EventFactory(feature_flags={"attendee_signup": True})
    signup_type = event.cfp.default_type
    signup_type.attendee_signup_required = True
    signup_type.save()
    plain_type = SubmissionTypeFactory(event=event)
    large_room = RoomFactory(event=event, capacity=20)
    small_room = RoomFactory(event=event, capacity=2)
    open_talk, full_talk, plain_talk = (
        SubmissionFactory(
            event=event, state=SubmissionStates.CONFIRMED, submission_type=sub_type
        )
        for sub_type in (signup_type, signup_type, plain_type)
    )
    with scope(event=event):
        schedule = event.wip_schedule
        for submission, room, hours in (
            (open_talk, large_room, 0),
            (full_talk, small_room, 0),
            (plain_talk, large_room, 1),
        ):
            TalkSlotFactory(
                submission=submission,
                schedule=schedule,
                room=room,
                start=event.datetime_from + dt.timedelta(hours=hours),
                end=event.datetime_from + dt.timedelta(hours=hours + 1),
                is_visible=True,
            )
        AttendeeSignupFactory.create_batch(2, submission=full_talk)
        data = build_widget_data(schedule)

    assert {talk["code"]: talk["signup_status"] for talk in data["talks"]} == {
        open_talk.code: "open",
        full_talk.code: "full",
        plain_talk.code: None,
    }
