# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import datetime as dt
import json
from pathlib import Path

import pytest
from django.contrib.auth.models import AnonymousUser
from django.db.models import Q
from django.urls import ResolverMatch
from django_scopes import scope
from jsonschema import validate
from lxml import etree

from pretalx.schedule.domain.release import freeze_schedule
from pretalx.schedule.interfaces.exporters import (
    FavedICalExporter,
    FrabJsonExporter,
    FrabXCalExporter,
    FrabXmlExporter,
    ICalExporter,
    ScheduleData,
)
from pretalx.submission.models import SubmissionStates
from tests.factories import (
    AttendeeSignupFactory,
    EventFactory,
    RoomFactory,
    ScheduleFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    TalkSlotFactory,
    TeamFactory,
    TrackFactory,
    UserFactory,
)

pytestmark = [pytest.mark.unit, pytest.mark.django_db]

FIXTURES_DIR = Path(__file__).parent.parent.parent / "fixtures"


def _days_with_talks(data):
    return [day for day in data if day["rooms"]]


def test_schedule_data_describes_days_rooms_and_talks(event, talk_slot):
    sd = ScheduleData(talk_slot.schedule)

    with scope(event=event):
        data = list(sd.data)

    assert set(sd.metadata) >= {"url", "base_url"}
    assert len(data) == event.duration
    assert data[0]["index"] == 1
    assert {"start", "end", "rooms"} <= set(data[0])
    (day,) = _days_with_talks(data)
    assert [room["talks"] for room in day["rooms"]] == [[talk_slot]]
    assert day["first_start"] == talk_slot.start
    assert day["last_end"] == talk_slot.local_end


@pytest.mark.parametrize(
    ("with_accepted", "expected_count"),
    ((False, 0), (True, 1)),
    ids=["excluded_without_accepted", "included_with_accepted"],
)
def test_schedule_data_data_invisible_talk_visibility(
    event, with_accepted, expected_count
):
    submission = SubmissionFactory(event=event, state=SubmissionStates.ACCEPTED)
    slot = TalkSlotFactory(submission=submission, is_visible=False)

    sd = ScheduleData(slot.schedule, with_accepted=with_accepted)

    with scope(event=event):
        data = list(sd.data)

    assert len(_days_with_talks(data)) == expected_count


@pytest.mark.parametrize(
    "slot_overrides",
    ({"start": None, "end": None}, {"room": None}),
    ids=["without_start", "without_room"],
)
def test_schedule_data_data_skips_incomplete_talk(event, slot_overrides):
    submission = SubmissionFactory(event=event)
    TalkSlotFactory(submission=submission, is_visible=True, **slot_overrides)
    schedule = event.wip_schedule

    sd = ScheduleData(schedule, with_accepted=True)

    with scope(event=event):
        data = list(sd.data)

    assert _days_with_talks(data) == []


def test_schedule_data_data_talks_filter_limits_talks(event):
    hidden_track = TrackFactory(event=event)
    shown = SubmissionFactory(event=event)
    hidden = SubmissionFactory(event=event, track=hidden_track)
    shown_slot = TalkSlotFactory(submission=shown, is_visible=True)
    TalkSlotFactory(submission=hidden, is_visible=True)

    sd = ScheduleData(
        event.wip_schedule,
        with_accepted=True,
        talks_filter=~Q(submission__track=hidden_track),
    )

    with scope(event=event):
        data = list(sd.data)

    talks = [
        talk
        for day in _days_with_talks(data)
        for room in day["rooms"]
        for talk in room["talks"]
    ]
    assert talks == [shown_slot]


def test_schedule_data_data_groups_talks_by_room_sorted_by_position(event):
    room_b = RoomFactory(event=event, name="Room B", position=2)
    room_a = RoomFactory(event=event, name="Room A", position=1)
    start = event.datetime_from
    TalkSlotFactory(
        submission=SubmissionFactory(event=event),
        room=room_b,
        is_visible=True,
        start=start,
        end=start + dt.timedelta(hours=1),
    )
    TalkSlotFactory(
        submission=SubmissionFactory(event=event),
        room=room_a,
        is_visible=True,
        start=start,
        end=start + dt.timedelta(hours=1),
    )
    TalkSlotFactory(
        submission=SubmissionFactory(event=event),
        room=room_a,
        is_visible=True,
        start=start + dt.timedelta(hours=2),
        end=start + dt.timedelta(hours=3),
    )

    sd = ScheduleData(event.wip_schedule, with_accepted=True)

    with scope(event=event):
        data = list(sd.data)

    (day,) = _days_with_talks(data)
    assert [(str(r["name"]), len(r["talks"])) for r in day["rooms"]] == [
        ("Room A", 2),
        ("Room B", 1),
    ]


def test_schedule_data_export_rooms_omits_only_hidden_rooms_without_sessions(event):
    visible = RoomFactory(event=event, name="Room A")
    RoomFactory(event=event, name="Attic", hidden=True)
    used_hidden = RoomFactory(event=event, name="Basement", hidden=True)
    for _ in range(2):
        TalkSlotFactory(
            submission=SubmissionFactory(event=event), room=used_hidden, is_visible=True
        )
    TalkSlotFactory(
        submission=SubmissionFactory(event=event),
        room=RoomFactory(event=event, name="Cellar", hidden=True),
        schedule=ScheduleFactory(event=event, version="v1"),
    )

    sd = ScheduleData(event.wip_schedule, with_accepted=True)

    with scope(event=event):
        assert list(sd.export_rooms) == [visible, used_hidden]


def test_schedule_data_data_assigns_late_night_talk_to_previous_day_and_skips_out_of_range(
    event,
):
    late_start = event.datetime_from + dt.timedelta(days=1, hours=2)
    late_slot = TalkSlotFactory(
        submission=SubmissionFactory(event=event),
        is_visible=True,
        start=late_start,
        end=late_start + dt.timedelta(hours=1),
    )
    out_of_range_start = event.datetime_from - dt.timedelta(days=7)
    TalkSlotFactory(
        submission=SubmissionFactory(event=event),
        is_visible=True,
        start=out_of_range_start,
        end=out_of_range_start + dt.timedelta(hours=1),
    )

    sd = ScheduleData(event.wip_schedule, with_accepted=True)

    with scope(event=event):
        data = list(sd.data)

    # The talk at 02:00 on day 2 is assigned to day 1, the one a week early is dropped.
    assert [room["talks"] for room in data[0]["rooms"]] == [[late_slot]]
    assert _days_with_talks(data[1:]) == []


def test_frab_xml_exporter_get_data(event, talk_slot):
    exporter = FrabXmlExporter(talk_slot.schedule)

    with scope(event=event):
        result = exporter.get_data()

    assert result.startswith("<?xml")
    assert "<schedule>" in result
    assert f"<acronym>{event.slug.replace('-', '')}</acronym>" in result
    assert '<generator name="pretalx" system="testserver"' in result


def test_frab_xcal_exporter_get_data(event, talk_slot):
    exporter = FrabXCalExporter(talk_slot.schedule)

    with scope(event=event):
        result = exporter.get_data()

    assert "vcalendar" in result.lower()
    assert "vevent" in result.lower()


def test_frab_json_exporter_get_data(event, talk_slot):
    RoomFactory(event=event, name="Attic", hidden=True)
    exporter = FrabJsonExporter(talk_slot.schedule)

    with scope(event=event):
        result = json.loads(exporter.get_data())
        expected_date = talk_slot.local_start.isoformat()
        expected_end = talk_slot.local_end.isoformat()
        expected_duration = talk_slot.export_duration

    assert "$schema" in result
    assert result["generator"]["name"] == "pretalx"
    assert result["generator"]["url"] == "http://testserver"
    conference = result["schedule"]["conference"]
    assert conference["acronym"] == event.slug.replace("-", "")
    assert conference["title"] == str(event.name)
    assert conference["start"] == event.date_from.strftime("%Y-%m-%d")
    assert conference["end"] == event.date_to.strftime("%Y-%m-%d")
    assert conference["time_zone_name"] == event.timezone
    assert "tracks" in conference
    assert [room["name"] for room in conference["rooms"]] == [str(talk_slot.room.name)]
    all_talks = [
        talk
        for day in conference["days"]
        for room_talks in day["rooms"].values()
        for talk in room_talks
    ]
    assert len(all_talks) == 1
    talk = all_talks[0]
    assert {"title", "code", "persons", "room"} <= set(talk)
    assert talk["date"] == expected_date
    assert talk["end"] == expected_end
    assert talk["duration"] == expected_duration


def test_ical_exporter_get_data(event, talk_slot):
    exporter = ICalExporter(talk_slot.schedule)

    with scope(event=event):
        result = exporter.get_data()

    assert "BEGIN:VCALENDAR" in result
    assert "BEGIN:VEVENT" in result
    assert "END:VCALENDAR" in result


@pytest.mark.parametrize(
    ("namespaces", "user_type", "expected"),
    (
        (["agenda"], "with_perm", True),
        (["orga"], "with_perm", False),
        (["agenda"], "anon", False),
        (["agenda"], "no_perm", False),
    ),
    ids=("all_conditions_met", "wrong_namespace", "unauthenticated", "no_permission"),
)
def test_faved_ical_exporter_is_public(rf, event, namespaces, user_type, expected):
    exporter = FavedICalExporter(event.wip_schedule)
    request = rf.get("/")
    request.resolver_match = ResolverMatch(lambda: None, (), {}, namespaces=namespaces)
    request.event = event

    match user_type:
        case "anon":
            request.user = AnonymousUser()
        case "with_perm":
            user = UserFactory()
            team = TeamFactory(organiser=event.organiser, all_events=True)
            team.members.add(user)
            request.user = user
        case _:
            request.user = UserFactory()

    assert exporter.is_public(request) is expected


def test_faved_ical_exporter_get_data_only_for_authenticated_users(
    rf, published_talk_slot
):
    event = published_talk_slot.submission.event
    exporter = FavedICalExporter(event.wip_schedule)
    anonymous = rf.get("/")
    anonymous.user = AnonymousUser()
    anonymous.event = event
    request = rf.get("/")
    request.user = UserFactory()
    request.event = event

    with scope(event=event):
        assert exporter.get_data(request=anonymous) is None
        result = exporter.get_data(request=request)

    assert "BEGIN:VCALENDAR" in result


def test_schedule_data_annotates_signup_status_when_feature_on():
    event = EventFactory(feature_flags={"attendee_signup": True})
    sub_type = SubmissionTypeFactory(event=event, attendee_signup_required=True)
    room = RoomFactory(event=event, capacity=1)
    submission = SubmissionFactory(
        event=event, state=SubmissionStates.CONFIRMED, submission_type=sub_type
    )
    with scope(event=event):
        schedule = event.wip_schedule
        TalkSlotFactory(
            submission=submission,
            schedule=schedule,
            room=room,
            start=event.datetime_from,
            end=event.datetime_from + dt.timedelta(hours=1),
            is_visible=True,
        )
        AttendeeSignupFactory(submission=submission)

        sd = ScheduleData(schedule)
        data = list(sd.data)

    talks = [
        talk
        for day in data
        for room_entry in day["rooms"]
        for talk in room_entry["talks"]
    ]
    assert [talk.signup_status for talk in talks] == ["full"]


@pytest.mark.parametrize(
    ("title", "expected_present", "expected_absent"),
    (
        # ESC stripped, so the "[31m" is literal text
        ("Talk\x1b[31mtitle", "Talk[31mtitle", "\x1b"),
        ("Rock <b> & roll", "Rock &lt;b&gt; &amp; roll", "<b>"),
    ),
    ids=("control-chars", "xml-special-chars"),
)
def test_frab_xcal_exporter_sanitizes_title(
    event, talk_slot, title, expected_present, expected_absent
):
    with scope(event=event):
        talk_slot.submission.title = title
        talk_slot.submission.save()
        result = FrabXCalExporter(talk_slot.schedule).get_data()

    assert expected_absent not in result
    assert expected_present in result


def test_frab_xml_exporter_strips_track_name_control_characters(event, talk_slot):
    with scope(event=event):
        track = TrackFactory(event=event, name="Tra\x1bck")
        talk_slot.submission.track = track
        talk_slot.submission.save()
        result = FrabXmlExporter(talk_slot.schedule).get_data()

    assert "\x1b" not in result
    assert "Track" in result


def test_frab_json_exporter_strips_control_characters(event, talk_slot):
    with scope(event=event):
        talk_slot.submission.title = "Talk\x1b[31mtitle"
        track = TrackFactory(event=event, name="Tra\x1bck")
        talk_slot.submission.track = track
        talk_slot.submission.save()
        talk_slot.room.name = "Roo\x9bm"
        talk_slot.room.save()
        result = FrabJsonExporter(talk_slot.schedule).get_data()

    assert "\x1b" not in result
    assert "\\u001b" not in result
    assert "\x9b" not in result
    assert "\\u009b" not in result
    parsed = json.loads(result)
    rooms = parsed["schedule"]["conference"]["days"][0]["rooms"]
    assert "Room" in rooms
    assert rooms["Room"][0]["title"] == "Talk[31mtitle"
    assert rooms["Room"][0]["track"] == "Track"


def test_frab_exporters_match_schemas(make_image):
    event = EventFactory(slug="Test.con-x")
    with scope(event=event):
        track = TrackFactory(event=event, name="90 Front Line")
        TrackFactory(event=event, name="日本語", pk=91)
        room = RoomFactory(event=event, name="日本語", pk=92)
        start = event.datetime_from + dt.timedelta(hours=10)
        TalkSlotFactory(
            submission=SubmissionFactory(
                event=event,
                track=track,
                image=make_image(),
                state=SubmissionStates.CONFIRMED,
            ),
            room=room,
            is_visible=True,
            start=start,
            end=start + dt.timedelta(hours=1),
        )
        TalkSlotFactory(
            submission=SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED),
            room=room,
            is_visible=True,
            start=start + dt.timedelta(hours=2),
            end=start + dt.timedelta(hours=3),
        )
        schedule, _ = freeze_schedule(event.wip_schedule, "v1", notify_speakers=False)
    xml_schema = etree.XMLSchema(etree.parse(FIXTURES_DIR / "schedule.xsd"))
    json_schema = json.loads((FIXTURES_DIR / "schedule.json").read_text())

    with scope(event=event):
        xml_result = FrabXmlExporter(schedule).get_data()
        json_result = json.loads(FrabJsonExporter(schedule).get_data())

    root = etree.fromstring(xml_result.encode())
    assert xml_schema.validate(root), xml_schema.error_log
    assert root.find("conference/acronym").text == "testconx"
    assert root.find("day/room/event/logo").text.startswith("http://testserver/")
    validate(instance=json_result, schema=json_schema)
    assert json_result["schedule"]["conference"]["acronym"] == "testconx"
