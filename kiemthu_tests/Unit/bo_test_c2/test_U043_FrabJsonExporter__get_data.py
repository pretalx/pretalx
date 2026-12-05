# U043 (FrabJsonExporter._get_data) — Bộ test Hộp trắng (C2)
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


def test_frab_json_exporter_get_data_hides_avatar_when_request_avatar_disabled(monkeypatch):
    tz = ZoneInfo("UTC")
    event = _make_event(tracks=[], request_avatar=False)
    room = _make_room(room_id=1, name="Main", position=1, description="Hall")
    speaker = SimpleNamespace(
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
    sub = SimpleNamespace(
        code="TALK1",
        id=101,
        image=None,
        urls=SimpleNamespace(
            public=SimpleNamespace(full=lambda: "https://example.com/talk/TALK1/"),
            feedback=SimpleNamespace(
                full=lambda: "https://example.com/talk/TALK1/feedback/"
            ),
        ),
        track=None,
        submission_type=SimpleNamespace(name="Talk"),
        content_locale="en",
        abstract="",
        description="",
        do_not_record=False,
        sorted_speakers=[speaker],
        public_resources=[],
        title="Talk",
    )
    talk = _make_talk(
        start=dt.datetime(2025, 5, 1, 10, 0, tzinfo=tz),
        local_end=dt.datetime(2025, 5, 1, 10, 30, tzinfo=tz),
        room=room,
        submission=sub,
        uuid="uuid-1",
    )
    monkeypatch.setattr(exporters, "get_base_url", lambda ev: "https://example.com")
    monkeypatch.setattr(exporters, "get_netloc", lambda ev: "example.com")
    monkeypatch.setattr(exporters, "rooms_for_schedule", lambda sched: [room])

    schedule = SimpleNamespace(event=event, talks=_DummyTalkQuery([talk]), version="1.2")
    result = FrabJsonExporter(schedule)._get_data()

    person_json = result["conference"]["days"][0]["rooms"]["Main"][0]["persons"][0]
    assert person_json["avatar"] is None
