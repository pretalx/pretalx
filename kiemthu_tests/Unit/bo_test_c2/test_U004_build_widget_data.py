# U004 (build_widget_data) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.schedule.enums import SlotType
from pretalx.schedule.interfaces import widget


pytestmark = pytest.mark.unit

class _HashableNS(SimpleNamespace):
    __hash__ = object.__hash__
    __eq__ = object.__eq__

class _DummyTalkQuery:
    def __init__(self, talks):
        self._talks = list(talks)
        self.calls = []

    def all(self):
        self.calls.append(("all",))
        return self

    def filter(self, **kwargs):
        self.calls.append(("filter", kwargs))
        return self

    def exclude(self, **kwargs):
        self.calls.append(("exclude", kwargs))
        return self

    def select_related(self, *fields):
        self.calls.append(("select_related", fields))
        return self

    def prefetch_related(self, *fields):
        self.calls.append(("prefetch_related", fields))
        return self

    def with_sorted_speakers(self):
        self.calls.append(("with_sorted_speakers",))
        return self

    def order_by(self, *fields):
        self.calls.append(("order_by", fields))
        return self

    def __iter__(self):
        return iter(self._talks)

def _make_schedule(
    talks,
    *,
    signup=False,
    request_do_not_record=False,
    request_avatar=False,
):
    event = SimpleNamespace(
        timezone="UTC",
        date_from=dt.date(2025, 5, 1),
        date_to=dt.date(2025, 5, 2),
        cfp=SimpleNamespace(
            request_do_not_record=request_do_not_record,
            request_avatar=request_avatar,
        ),
        get_feature_flag=lambda name: signup if name == "attendee_signup" else False,
    )
    return SimpleNamespace(
        pk=7,
        version="2.0",
        event=event,
        talks=_DummyTalkQuery(talks),
    )


def test_build_widget_data_full_branches(monkeypatch):
    room1 = _HashableNS(id=1, name="Room 1", description="Main")
    room2 = _HashableNS(id=2, name="Room 2", description="Unused")
    monkeypatch.setattr(widget, "rooms_for_schedule", lambda s: [room1, room2])

    annotated = []
    monkeypatch.setattr(
        widget,
        "annotate_slot_signup_status",
        lambda qs: annotated.append(qs) or qs,
    )

    track1 = _HashableNS(
        id=10, name="Track B", description="Desc B", color="#111", position=None
    )
    track2 = _HashableNS(
        id=11, name="Track A", description="Desc A", color="#222", position=1
    )
    tag_b = _HashableNS(pk=20, tag="Beta", color="#aaa")
    tag_a = _HashableNS(pk=21, tag="alpha", color="#bbb")

    speaker_with_pic = _HashableNS(
        code="S1",
        get_display_name=lambda: "Speaker One",
        get_avatar_url=lambda event: "https://example.com/a.png",
        profile_picture_id=55,
        profile_picture=SimpleNamespace(
            get_avatar_url=lambda event, thumbnail=None: f"https://example.com/{thumbnail}.png"
        ),
    )
    speaker_no_pic = _HashableNS(
        code="S2",
        get_display_name=lambda: "Speaker Two",
        get_avatar_url=lambda event: "",
        profile_picture_id=None,
        profile_picture=None,
    )

    updated = dt.datetime(2025, 5, 1, 9, 0, tzinfo=dt.timezone.utc)
    start = dt.datetime(2025, 5, 1, 10, 0, tzinfo=dt.timezone.utc)
    end = dt.datetime(2025, 5, 1, 10, 30, tzinfo=dt.timezone.utc)

    talk_valid = SimpleNamespace(
        id=101,
        room=room1,
        room_id=1,
        start=start,
        end=end,
        local_start=start,
        local_end=end,
        updated=updated,
        signup_status="available",
        submission=SimpleNamespace(
            code="T1",
            title="Valid Talk",
            abstract="Abs",
            track=track1,
            track_id=10,
            sorted_speakers=[speaker_with_pic, speaker_no_pic],
            public_tags=[tag_b, tag_a],
            get_duration=lambda: 30,
            content_locale="en",
            content_language_tag="en",
            state="confirmed",
            do_not_record=True,
        ),
    )
    talk_duration_zero_with_times = SimpleNamespace(
        id=102,
        room=None,
        room_id=None,
        start=start,
        end=end,
        local_start=start,
        local_end=end,
        updated=updated,
        signup_status="full",
        submission=SimpleNamespace(
            code="T2",
            title="Zero Duration With Times",
            abstract="Abs 2",
            track=track2,
            track_id=11,
            sorted_speakers=[],
            public_tags=[],
            get_duration=lambda: 0,
            content_locale="en",
            content_language_tag="en",
            state="accepted",
            do_not_record=False,
        ),
    )
    talk_skipped = SimpleNamespace(
        id=103,
        room=room1,
        room_id=1,
        start=None,
        end=None,
        submission=SimpleNamespace(get_duration=lambda: 0),
    )
    break_slot = SimpleNamespace(
        id=104,
        room=room1,
        room_id=1,
        start=start,
        local_end=end,
        description="Coffee Break",
        slot_type=SlotType.BREAK,
        submission=None,
    )

    schedule = _make_schedule(
        [talk_valid, talk_duration_zero_with_times, talk_skipped, break_slot],
        signup=True,
        request_do_not_record=True,
        request_avatar=True,
    )

    result = widget.build_widget_data(
        schedule,
        all_talks=True,
        filter_updated=updated,
        all_rooms=False,
        include_blockers=False,
    )

    assert len(annotated) == 1
    assert ("all",) in schedule.talks.calls
    assert ("exclude", {"slot_type": SlotType.BLOCKER}) in schedule.talks.calls
    assert ("filter", {"updated__gte": updated}) in schedule.talks.calls

    assert len(result["talks"]) == 3
    t1, t2, b1 = result["talks"]
    assert t1["state"] == "confirmed"
    assert t1["do_not_record"] is True
    assert t1["signup_status"] == "available"
    assert t2["code"] == "T2"
    assert b1 == {
        "id": 104,
        "title": "Coffee Break",
        "start": start,
        "end": end,
        "room": 1,
        "slot_type": SlotType.BREAK,
    }

    assert [t["id"] for t in result["tracks"]] == [10, 11]
    assert [t["name"] for t in result["tags"]] == ["alpha", "Beta"]
    assert [r["id"] for r in result["rooms"]] == [1]

    speakers_by_code = {s["code"]: s for s in result["speakers"]}
    assert speakers_by_code["S1"]["avatar"] == "https://example.com/a.png"
    assert (
        speakers_by_code["S1"]["avatar_thumbnail_default"]
        == "https://example.com/default.png"
    )
    assert (
        speakers_by_code["S1"]["avatar_thumbnail_tiny"]
        == "https://example.com/tiny.png"
    )
    assert speakers_by_code["S2"]["avatar"] is None
    assert speakers_by_code["S2"]["avatar_thumbnail_default"] is None
    assert speakers_by_code["S2"]["avatar_thumbnail_tiny"] is None


def test_build_widget_data_defaults_and_no_avatar(monkeypatch):
    room1 = _HashableNS(id=1, name="Room 1", description="Main")
    monkeypatch.setattr(widget, "rooms_for_schedule", lambda s: [room1])

    speaker = _HashableNS(
        code="S1",
        get_display_name=lambda: "Speaker One",
        get_avatar_url=lambda event: "https://example.com/a.png",
        profile_picture_id=55,
        profile_picture=SimpleNamespace(get_avatar_url=lambda *a, **kw: "unused"),
    )
    updated = dt.datetime(2025, 5, 1, 9, 0, tzinfo=dt.timezone.utc)
    start = dt.datetime(2025, 5, 1, 10, 0, tzinfo=dt.timezone.utc)
    end = dt.datetime(2025, 5, 1, 10, 30, tzinfo=dt.timezone.utc)

    talk = SimpleNamespace(
        id=201,
        room=None,
        room_id=None,
        start=start,
        end=end,
        local_start=start,
        local_end=end,
        updated=updated,
        submission=SimpleNamespace(
            code="T3",
            title="Public Talk",
            abstract="Abs",
            track=None,
            track_id=None,
            sorted_speakers=[speaker],
            public_tags=[],
            get_duration=lambda: 30,
            content_locale="en",
            content_language_tag="en",
        ),
    )

    schedule = _make_schedule(
        [talk],
        signup=False,
        request_do_not_record=False,
        request_avatar=False,
    )

    result = widget.build_widget_data(
        schedule,
        all_talks=False,
        filter_updated=None,
        all_rooms=True,
        include_blockers=True,
    )

    assert ("filter", {"is_visible": True}) in schedule.talks.calls
    assert not any(c[0] == "exclude" for c in schedule.talks.calls)
    assert len(result["talks"]) == 1
    t = result["talks"][0]
    assert "state" not in t
    assert "do_not_record" not in t
    assert "signup_status" not in t
    assert result["tracks"] == []
    assert result["tags"] == []
    assert [r["id"] for r in result["rooms"]] == [1]
    assert result["speakers"] == [
        {
            "code": "S1",
            "name": "Speaker One",
            "avatar": None,
            "avatar_thumbnail_default": None,
            "avatar_thumbnail_tiny": None,
        }
    ]
