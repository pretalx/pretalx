import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pytest
from django.db.models import Q

from pretalx.schedule.interfaces import exporters
from pretalx.schedule.interfaces.exporters import FrabJsonExporter, ScheduleData

pytestmark = pytest.mark.unit


class _DummyTalkQuery:
    def __init__(self, talks):
        self._talks = list(talks)
        self.calls = []

    def all(self):
        self.calls.append(("all",))
        return self

    def filter(self, *args, **kwargs):
        self.calls.append(("filter", args, kwargs))
        return self

    def select_related(self, *fields):
        self.calls.append(("select_related", fields))
        return self

    def with_sorted_speakers(self):
        self.calls.append(("with_sorted_speakers",))
        return self

    def order_by(self, *fields):
        self.calls.append(("order_by", fields))
        return self

    def prefetch_related(self, *fields):
        self.calls.append(("prefetch_related", fields))
        return self

    def __iter__(self):
        return iter(self._talks)


def _make_event(*, signup=False, tracks=(), request_avatar=True):
    tz = ZoneInfo("UTC")
    return SimpleNamespace(
        tz=tz,
        timezone="UTC",
        slug="testconf",
        name="TestConf",
        date_from=dt.date(2025, 5, 1),
        date_to=dt.date(2025, 5, 2),
        datetime_from=dt.datetime(2025, 5, 1, 9, 0, tzinfo=tz),
        duration=2,
        visible_primary_color="#123456",
        cfp=SimpleNamespace(request_avatar=request_avatar),
        tracks=SimpleNamespace(all=lambda: list(tracks)),
        urls=SimpleNamespace(
            schedule=SimpleNamespace(full=lambda: "https://example.com/schedule/")
        ),
        get_feature_flag=lambda name: signup if name == "attendee_signup" else False,
    )


def _make_room(room_id=1, name="Main", position=1, description="Hall A", capacity=100):
    return SimpleNamespace(
        id=room_id,
        uuid=f"room-uuid-{room_id}",
        slug=name.lower(),
        name=name,
        description=description,
        position=position,
        capacity=capacity,
    )


def _make_talk(
    *,
    start=None,
    local_end=None,
    room=None,
    submission=None,
    uuid="talk-uuid",
    export_duration="00:30",
    frab_slug="testconf-1-talk",
):
    return SimpleNamespace(
        uuid=uuid,
        start=start,
        local_start=start,
        local_end=local_end,
        room=room,
        submission=submission,
        export_duration=export_duration,
        frab_slug=frab_slug,
    )


def test_schedule_data_groups_sorts_and_filters_talks(monkeypatch):
    tz = ZoneInfo("UTC")
    event = _make_event(signup=True)
    room_a = _make_room(room_id=10, name="Room A", position=2)
    room_b = _make_room(room_id=5, name="Room B", position=None)

    annotated_calls = []
    monkeypatch.setattr(
        exporters,
        "annotate_slot_signup_status",
        lambda qs: annotated_calls.append(qs) or qs,
    )

    # Talks covering all skip/date-shift/min-max/room-grouping branches
    no_start = _make_talk(start=None, room=room_a, submission=SimpleNamespace())
    no_room = _make_talk(
        start=dt.datetime(2025, 5, 1, 10, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 10, 30, tzinfo=tz),
        room=None,
        submission=SimpleNamespace(),
    )
    break_talk = _make_talk(
        start=dt.datetime(2025, 5, 1, 11, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 11, 15, tzinfo=tz),
        room=room_a,
        submission=None,
    )
    out_of_range = _make_talk(
        start=dt.datetime(2025, 5, 10, 10, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 10, 10, 30, tzinfo=tz),
        room=room_a,
        submission=SimpleNamespace(),
    )
    day1_early = _make_talk(
        start=dt.datetime(2025, 5, 1, 2, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 3, 0, tzinfo=tz),
        room=room_a,
        submission=SimpleNamespace(),
    )
    day1_later = _make_talk(
        start=dt.datetime(2025, 5, 1, 14, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 15, 0, tzinfo=tz),
        room=room_a,
        submission=SimpleNamespace(),
    )
    day1_earlier_than_later_shorter_end = _make_talk(
        start=dt.datetime(2025, 5, 1, 13, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 13, 30, tzinfo=tz),
        room=room_b,
        submission=SimpleNamespace(),
    )
    day2_after_midnight = _make_talk(
        start=dt.datetime(2025, 5, 2, 1, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 2, 1, 30, tzinfo=tz),
        room=room_b,
        submission=SimpleNamespace(),
    )
    # Order so day1_later sets first_start=14:00, then day1_earlier lowers first_start
    # and day1_earlier_than_later_shorter_end tests non-updating last_end
    talks_query = _DummyTalkQuery(
        [
            no_start,
            no_room,
            break_talk,
            out_of_range,
            day1_later,
            day1_early,
            day1_earlier_than_later_shorter_end,
            day2_after_midnight,
        ]
    )
    schedule = SimpleNamespace(event=event, talks=talks_query, version="1.0")
    exporter = ScheduleData(
        schedule,
        with_accepted=False,
        with_breaks=False,
        talks_filter=Q(is_visible=True),
        with_tags=True,
    )
    exporter.with_resources = True

    days = list(exporter.data)

    assert len(days) == 2
    assert len(annotated_calls) == 1
    assert ("filter", (), {"is_visible": True}) in talks_query.calls
    assert ("prefetch_related", ("submission__resources",)) in talks_query.calls
    assert ("prefetch_related", ("submission__tags",)) in talks_query.calls

    day1, day2 = days
    assert day1["index"] == 1
    assert day1["first_start"] == dt.datetime(2025, 5, 1, 2, 0, tzinfo=tz)
    assert day1["last_end"] == dt.datetime(2025, 5, 2, 1, 30, tzinfo=tz)
    # Room A has position=2, Room B has position=None (uses id=5) -> Room A first
    assert [r["name"] for r in day1["rooms"]] == ["Room A", "Room B"]
    assert day1["rooms"][0]["talks"] == [day1_later, day1_early]
    # day2_after_midnight shifted to day 1 because hour < 3 and talk_date != date_from
    assert day1["rooms"][1]["talks"] == [
        day1_earlier_than_later_shorter_end,
        day2_after_midnight,
    ]
    assert day2["rooms"] == []


def test_schedule_data_with_accepted_and_breaks_and_no_optional_flags():
    tz = ZoneInfo("UTC")
    event = _make_event(signup=False)
    room = _make_room(room_id=1, name="Main", position=1)
    break_talk = _make_talk(
        start=dt.datetime(2025, 5, 1, 12, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 12, 30, tzinfo=tz),
        room=room,
        submission=None,
    )
    talks_query = _DummyTalkQuery([break_talk])
    schedule = SimpleNamespace(event=event, talks=talks_query, version="1.0")

    exporter = ScheduleData(
        schedule,
        with_accepted=True,
        with_breaks=True,
        talks_filter=None,
        with_tags=False,
    )
    days = list(exporter.data)

    assert ("all",) in talks_query.calls
    assert not any(c[0] == "prefetch_related" for c in talks_query.calls)
    assert len(days[0]["rooms"][0]["talks"]) == 1


def test_frab_json_exporter_get_data_builds_full_structure(monkeypatch):
    tz = ZoneInfo("UTC")
    track = SimpleNamespace(name="Security", slug="security", color="#00ff00")
    event = _make_event(tracks=[track], request_avatar=True)
    room1 = _make_room(room_id=1, name="Main", position=1, description="Big hall")
    room2 = _make_room(room_id=2, name="Side", position=2, description="")

    speaker_with_avatar = SimpleNamespace(
        code="SPK1",
        get_display_name=lambda: "Alice",
        profile_picture_id=10,
        profile_picture=SimpleNamespace(
            get_avatar_url=lambda event: "https://example.com/avatar.png"
        ),
        biography="Bio",
        guid="spk-guid-1",
        urls=SimpleNamespace(
            public=SimpleNamespace(full=lambda: "https://example.com/speakers/SPK1/")
        ),
    )
    speaker_without_avatar = SimpleNamespace(
        code="SPK2",
        get_display_name=lambda: "Bob",
        profile_picture_id=None,
        profile_picture=None,
        biography="",
        guid="spk-guid-2",
        urls=SimpleNamespace(
            public=SimpleNamespace(full=lambda: "https://example.com/speakers/SPK2/")
        ),
    )
    res_link = SimpleNamespace(
        description="Slides",
        link="https://example.com/slides",
        resource=None,
    )
    res_file = SimpleNamespace(
        description="PDF",
        link="",
        resource=SimpleNamespace(url="/media/slides.pdf"),
    )

    sub_full = SimpleNamespace(
        code="TALK1",
        id=101,
        image=True,
        urls=SimpleNamespace(
            image=SimpleNamespace(full=lambda: "https://example.com/logo.png"),
            public=SimpleNamespace(full=lambda: "https://example.com/talk/TALK1/"),
            feedback=SimpleNamespace(
                full=lambda: "https://example.com/talk/TALK1/feedback/"
            ),
        ),
        track=track,
        submission_type=SimpleNamespace(name="Talk"),
        content_locale="en",
        abstract="Abstract",
        description="Description",
        do_not_record=False,
        sorted_speakers=[speaker_with_avatar, speaker_without_avatar],
        public_resources=[res_link, res_file],
        title="Opening Keynote",
    )
    sub_minimal = SimpleNamespace(
        code="TALK2",
        id=102,
        image=None,
        urls=SimpleNamespace(
            image=SimpleNamespace(full=lambda: "unused"),
            public=SimpleNamespace(full=lambda: "https://example.com/talk/TALK2/"),
            feedback=SimpleNamespace(
                full=lambda: "https://example.com/talk/TALK2/feedback/"
            ),
        ),
        track=None,
        submission_type=SimpleNamespace(name="Workshop"),
        content_locale="de",
        abstract="Abs 2",
        description="Desc 2",
        do_not_record=True,
        sorted_speakers=[],
        public_resources=[],
        title="Lightning",
    )

    talk1 = _make_talk(
        start=dt.datetime(2025, 5, 1, 10, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 10, 30, tzinfo=tz),
        room=room1,
        submission=sub_full,
        uuid="uuid-1",
    )
    talk2 = _make_talk(
        start=dt.datetime(2025, 5, 1, 11, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 11, 30, tzinfo=tz),
        room=room2,
        submission=sub_minimal,
        uuid="uuid-2",
    )

    monkeypatch.setattr(exporters, "get_base_url", lambda ev: "https://example.com")
    monkeypatch.setattr(exporters, "get_netloc", lambda ev: "example.com")
    monkeypatch.setattr(exporters, "rooms_for_schedule", lambda sched: [room1, room2])

    talks_query = _DummyTalkQuery([talk1, talk2])
    schedule = SimpleNamespace(event=event, talks=talks_query, version="1.2")
    exporter = FrabJsonExporter(schedule)

    result = exporter._get_data()

    assert result["version"] == "1.2"
    assert result["url"] == "https://example.com/schedule/"
    assert result["base_url"] == "https://example.com"
    conf = result["conference"]
    assert conf["acronym"] == "testconf"
    assert conf["rooms"][0]["description"] == "Big hall"
    assert conf["rooms"][1]["description"] is None
    assert conf["tracks"] == [{"name": "Security", "slug": "security", "color": "#00ff00"}]

    day1_rooms = conf["days"][0]["rooms"]
    t1_json = day1_rooms["Main"][0]
    assert t1_json["logo"] == "https://example.com/logo.png"
    assert t1_json["track"] == "Security"
    assert t1_json["persons"][0]["avatar"] == "https://example.com/avatar.png"
    assert t1_json["persons"][1]["avatar"] is None
    assert t1_json["links"] == [
        {"title": "Slides", "url": "https://example.com/slides", "type": "related"}
    ]
    assert t1_json["attachments"] == [
        {"title": "PDF", "url": "/media/slides.pdf", "type": "related"}
    ]

    t2_json = day1_rooms["Side"][0]
    assert t2_json["logo"] is None
    assert t2_json["track"] is None
    assert t2_json["persons"] == []
    assert t2_json["links"] == []
    assert t2_json["attachments"] == []
