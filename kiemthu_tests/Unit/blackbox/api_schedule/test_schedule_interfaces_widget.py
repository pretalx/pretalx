import datetime as dt
from zoneinfo import ZoneInfo

import pytest

from pretalx.schedule.enums import SlotType
from pretalx.schedule.interfaces.widget import build_widget_data
from pretalx.schedule.models import TalkSlot
from tests.factories import (
    EventFactory,
    ProfilePictureFactory,
    RoomFactory,
    ScheduleFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    TagFactory,
    TalkSlotFactory,
    TrackFactory,
)

BERLIN = ZoneInfo("Europe/Berlin")


def B(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=BERLIN)


def _event(signup, do_not_record, avatar):
    event = EventFactory(
        timezone="Europe/Berlin",
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, 12),
        feature_flags={"attendee_signup": signup},
    )
    event.cfp.fields["do_not_record"] = {"visibility": "optional" if do_not_record else "do_not_ask"}
    event.cfp.fields["avatar"] = {"visibility": "optional" if avatar else "do_not_ask"}
    event.cfp.save()
    return event


def _slot(schedule, room, start, submission=None, **kwargs):
    return TalkSlotFactory(
        schedule=schedule, submission=submission, room=room,
        start=start, end=start + dt.timedelta(hours=1) if start else None, **kwargs,
    )


def _sub(event, speakers=(), tags=(), **kwargs):
    sub = SubmissionFactory(event=event, state="confirmed", **kwargs)
    for sp in speakers:
        sub.speakers.add(sp)
    for tag in tags:
        sub.tags.add(tag)
    return sub


@pytest.mark.django_db
def test_U004_BB_01():
    event = _event(signup=True, do_not_record=True, avatar=True)
    sch = ScheduleFactory(event=event, version="v1")
    r1 = RoomFactory(event=event)
    RoomFactory(event=event)
    track_a = TrackFactory(event=event, position=2)
    pic = ProfilePictureFactory(
        avatar="avatars/s.png", avatar_thumbnail="avatars/s_t.png", avatar_thumbnail_tiny="avatars/s_tt.png"
    )
    s = SpeakerFactory(event=event, profile_picture=pic)
    v1 = _slot(sch, r1, B(10), _sub(event, [s], track=track_a))
    v2 = _slot(sch, r1, B(12), _sub(event, [s], track=track_a))
    _slot(sch, r1, B(14), _sub(event), is_visible=False)
    _slot(sch, r1, B(16), slot_type=SlotType.BLOCKER, is_visible=True)
    res = build_widget_data(sch, all_talks=False, filter_updated=None, all_rooms=False, include_blockers=False)
    assert (res["version"], res["schedule_id"], res["timezone"]) == ("v1", sch.pk, "Europe/Berlin")
    assert (res["event_start"], res["event_end"]) == ("2026-06-10", "2026-06-12")
    assert [t["id"] for t in res["talks"]] == [v1.pk, v2.pk]
    for talk in res["talks"]:
        assert "state" not in talk and "signup_status" in talk and "do_not_record" in talk
    assert [r["id"] for r in res["rooms"]] == [r1.id]
    assert [t["id"] for t in res["tracks"]] == [track_a.id]
    assert [sp["code"] for sp in res["speakers"]] == [s.code]
    speaker = res["speakers"][0]
    for key in ("avatar", "avatar_thumbnail_default", "avatar_thumbnail_tiny"):
        assert speaker[key].startswith("http")


@pytest.mark.django_db
def test_U004_BB_02():
    event = _event(signup=False, do_not_record=False, avatar=False)
    sch = ScheduleFactory(event=event, version="v1")
    r1 = RoomFactory(event=event, position=1)
    r2 = RoomFactory(event=event, position=2)
    track_b = TrackFactory(event=event, position=None)
    track_a = TrackFactory(event=event, position=2)
    beta = TagFactory(event=event, tag="beta", is_public=True)
    alpha = TagFactory(event=event, tag="Alpha", is_public=True)
    private = TagFactory(event=event, tag="x", is_public=False)
    sp = SpeakerFactory(event=event)
    v = _slot(sch, r1, B(10), _sub(event, [sp], [beta], track=track_b))
    h = _slot(sch, r1, B(14), _sub(event, [], [alpha, private], track=track_a), is_visible=False)
    k = _slot(sch, r1, B(16), slot_type=SlotType.BLOCKER)
    brk = _slot(sch, r1, B(12), slot_type=SlotType.BREAK, description="Lunch")
    res = build_widget_data(
        sch, all_talks=True, filter_updated=dt.datetime(2026, 1, 1, tzinfo=dt.UTC),
        all_rooms=True, include_blockers=True,
    )
    talks = {t["id"]: t for t in res["talks"]}
    assert set(talks) == {v.pk, h.pk, k.pk, brk.pk}
    assert "state" in talks[v.pk] and "state" in talks[h.pk]
    assert talks[k.pk]["slot_type"] == "blocker"
    assert talks[brk.pk] == {
        "id": brk.pk, "title": brk.description, "start": brk.start,
        "end": brk.local_end, "room": r1.id, "slot_type": "break",
    }
    assert str(talks[brk.pk]["title"]) == "Lunch"
    for t in (talks[v.pk], talks[h.pk]):
        assert "signup_status" not in t and "do_not_record" not in t
    assert [r["id"] for r in res["rooms"]] == [r1.id, r2.id]
    assert [t["id"] for t in res["tracks"]] == [track_b.id, track_a.id]
    assert [t["name"] for t in res["tags"]] == ["Alpha", "beta"]
    assert res["speakers"] == [
        {"code": sp.code, "name": sp.get_display_name(), "avatar": None,
         "avatar_thumbnail_default": None, "avatar_thumbnail_tiny": None}
    ]


@pytest.mark.django_db
def test_U004_BB_03():
    event = _event(signup=False, do_not_record=False, avatar=False)
    sch = ScheduleFactory(event=event, version="v1")
    stype = SubmissionTypeFactory(event=event, default_duration=0)
    sub = _sub(event, duration=None, submission_type=stype)
    _slot(sch, RoomFactory(event=event), None, sub)
    assert build_widget_data(sch)["talks"] == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "updated, expected",
    [((12, 0, 0), True), ((11, 59, 59), False), ((12, 0, 1), True)],
    ids=["U004-BB-04", "U004-BB-05", "U004-BB-06"],
)
def test_widget_filter_updated(updated, expected):
    event = _event(signup=False, do_not_record=False, avatar=False)
    sch = ScheduleFactory(event=event, version="v1")
    talk = _slot(sch, RoomFactory(event=event), B(10), _sub(event))
    TalkSlot.objects.filter(pk=talk.pk).update(
        updated=dt.datetime(2026, 6, 1, *updated, tzinfo=dt.UTC)
    )
    res = build_widget_data(sch, filter_updated=dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC))
    assert (talk.pk in [t["id"] for t in res["talks"]]) is expected
