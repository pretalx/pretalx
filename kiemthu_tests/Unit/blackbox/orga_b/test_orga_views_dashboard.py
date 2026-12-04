import datetime as dt
from unittest.mock import Mock

import pytest
from django_scopes import scope
from freezegun import freeze_time

from pretalx.orga.views.dashboard import EventDashboardView
from pretalx.schedule.domain.release import freeze_schedule
from pretalx.submission.models import SubmissionStates
from tests.factories import (
    EventFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)
from tests.utils import make_orga_user, make_published_schedule, make_request, make_view

PATCH = "pretalx.orga.views.dashboard."


# ---------- get_attention_items ----------


def _attention(mocker, *, public=True, cfp_open=False, blocker=None, missing=0,
               mail_perm=True, outbox=0, can_change=True, counts=(0, 0)):
    event = EventFactory(is_public=public)
    event.cfp.__dict__["is_open"] = cfp_open
    blocker_mock = mocker.patch(PATCH + "access_code_blocker", return_value=blocker)
    outbox_mock = mocker.patch(PATCH + "outbox_mails")
    outbox_mock.return_value.count.return_value = outbox
    user = Mock(has_perm=lambda perm, obj: mail_perm and perm == "mail.list_queuedmail")
    view = make_view(EventDashboardView, make_request(event, user=user))
    view.__dict__["reviews_missing"] = missing
    items = view.get_attention_items(can_change, {"pending": counts[0], "accepted": counts[1]})
    return event, items, blocker_mock, outbox_mock


@pytest.mark.django_db
def test_U053_BB_01(mocker):
    event, items, __, __ = _attention(
        mocker, public=False, cfp_open=True, blocker="track", missing=2, outbox=1, counts=(1, 1)
    )
    assert len(items) == 6
    assert items[0] == {"type": "live"}
    assert items[1]["url"] == event.cfp.urls.tracks
    assert str(items[1]["action"]) == "Tracks" and items[1]["warning"] is True
    assert [i["count"] for i in items[2:]] == [2, 1, 1, 1]
    assert items[2]["url"] == event.orga_urls.reviews
    assert items[5]["url"] == event.orga_urls.outbox


@pytest.mark.django_db
def test_U053_BB_02(mocker):
    event, items, __, __ = _attention(mocker, cfp_open=True, blocker="submission_type")
    assert len(items) == 1
    assert str(items[0]["text"]) == "Your CfP is open, but nobody can submit a proposal without an access code."
    assert items[0]["url"] == event.cfp.urls.types
    assert str(items[0]["action"]) == "Session types" and items[0]["warning"] is True


@pytest.mark.django_db
def test_U053_BB_03(mocker):
    __, items, __, outbox = _attention(mocker, cfp_open=True, blocker=None, mail_perm=False, outbox=5)
    assert items == []
    outbox.assert_not_called()


@pytest.mark.django_db
def test_U053_BB_04(mocker):
    __, items, blocker, __ = _attention(mocker, public=False, cfp_open=True, blocker="track", can_change=False)
    assert items == []
    blocker.assert_not_called()


@pytest.mark.django_db
def test_U053_BB_05(mocker):
    __, items, __, __ = _attention(mocker, outbox=0)
    assert items == []


@pytest.mark.django_db
def test_U053_BB_06(mocker):
    event, items, __, __ = _attention(mocker, outbox=1)
    assert items[0]["count"] == 1
    assert str(items[0]["text"]) == "email is waiting in the outbox"
    assert items[0]["url"] == event.orga_urls.outbox


@pytest.mark.django_db
@pytest.mark.parametrize(
    "missing, text",
    [(1, "proposal is waiting for your review"), (2, "proposals are waiting for your review")],
    ids=["U053-BB-07", "U053-BB-08"],
)
def test_attention_reviews(mocker, missing, text):
    event, items, __, __ = _attention(mocker, missing=missing, mail_perm=False)
    assert len(items) == 1
    assert items[0]["count"] == missing and str(items[0]["text"]) == text
    assert items[0]["url"] == event.orga_urls.reviews
    assert str(items[0]["action"]) == "Review now"


@pytest.mark.django_db
def test_U053_BB_09(mocker):
    event, items, __, __ = _attention(mocker, counts=(1, 0))
    states = "&".join(
        f"state=pending_state__{s}" for s, __ in SubmissionStates.choices if s != "draft"
    )
    assert items[0]["count"] == 1
    assert items[0]["url"] == event.orga_urls.submissions + "?" + states
    assert str(items[0]["action"]) == "See changes"


@pytest.mark.django_db
def test_U053_BB_10(mocker):
    event, items, __, __ = _attention(mocker, counts=(0, 1))
    assert items[0]["count"] == 1
    assert str(items[0]["text"]) == "session is still unconfirmed"
    assert items[0]["url"] == event.orga_urls.submissions + "?state=accepted"
    assert str(items[0]["action"]) == "Show"


# ---------- get_context_data ----------

FROM, TO = dt.date(2026, 6, 10), dt.date(2026, 6, 12)


def _event(public=True, date_to=TO):
    return EventFactory(is_public=public, date_from=FROM, date_to=date_to)


def _ctx(event, mocker, today="2026-06-01", plugin_tiles=()):
    mocker.patch.object(EventDashboardView, "get_plugin_tiles", return_value=list(plugin_tiles))
    user = make_orga_user(event, can_change_event_settings=True)
    view = make_view(EventDashboardView, make_request(event, user=user))
    with freeze_time(f"{today} 12:00:00"):
        return view.get_context_data()


def _tile(ctx, small):
    found = [t for t in ctx["tiles"] if str(t.get("small")) == small]
    return found[0] if found else None


def _no_date_tile(ctx):
    return not any(
        "event start" in str(t.get("small")) or "event end" in str(t.get("small")) for t in ctx["tiles"]
    )


@pytest.mark.django_db
def test_U065_BB_01(mocker):
    event = _event(public=False)
    speakers = [SpeakerFactory(event=event) for __ in range(3)]
    for i in range(5):
        sub = SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED)
        sub.speakers.add(speakers[i % 3])
        TalkSlotFactory(submission=sub, is_visible=True)
    with scope(event=event):
        freeze_schedule(event.wip_schedule, "v1", notify_speakers=False)
    blockers = mocker.patch(PATCH + "activation_blockers", return_value=(["b1"], []))
    plugin = {"large": "p", "priority": 20}
    ctx = _ctx(event, mocker, plugin_tiles=[plugin])
    assert {"large": 9, "small": "days until event start", "priority": 10} in [
        {**t, "small": str(t["small"])} for t in ctx["tiles"] if t["priority"] == 10
    ]
    sessions = _tile(ctx, "sessions")
    assert sessions["large"] == 5 and sessions["priority"] == 55
    legend = {str(x["label"]): (x["count"], x["color"]) for x in sessions["legend"]}
    assert legend == {"confirmed": (5, "success"), "unconfirmed": (0, "neutral")}
    assert (_tile(ctx, "proposals")["large"], _tile(ctx, "proposals")["priority"]) == (5, 60)
    assert (_tile(ctx, "speakers")["large"], _tile(ctx, "speakers")["priority"]) == (3, 56)
    assert ctx["activation_blockers"] == ["b1"]
    assert blockers.call_args.kwargs["check"] is True
    priorities = [t.get("priority") or 100 for t in ctx["tiles"]]
    assert priorities == sorted(priorities)
    assert ctx["tiles"].index(plugin) > ctx["tiles"].index(_tile(ctx, "days until event start"))


@pytest.mark.django_db
def test_U065_BB_02(mocker):
    event = _event(public=True)
    for state in ("accepted", "accepted", "confirmed"):
        SubmissionFactory(event=event, state=state)
    plugin = {"large": "p"}
    ctx = _ctx(event, mocker, today="2026-06-11", plugin_tiles=[plugin])
    assert (ctx["running_day"], ctx["running_day_total"]) == (2, 3)
    assert _no_date_tile(ctx)
    sessions = _tile(ctx, "sessions")
    assert sessions["large"] == 3
    assert {str(x["label"]): x["color"] for x in sessions["legend"]}["unconfirmed"] == "danger"
    assert ctx["activation_blockers"] == []
    assert ctx["tiles"][-1] is plugin


@pytest.mark.django_db
@pytest.mark.parametrize(
    "today, large, small",
    [("2026-06-20", 8, "days since event end"), ("2026-06-13", 1, "day since event end")],
    ids=["U065-BB-03", "U065-BB-12"],
)
def test_dashboard_since_end(mocker, today, large, small):
    ctx = _ctx(_event(), mocker, today=today)
    assert {"large": large, "small": small, "priority": 80} in [
        {**t, "small": str(t["small"])} for t in ctx["tiles"] if t["priority"] == 80 and "url" not in t
    ]
    assert "running_day" not in ctx
    if today == "2026-06-20":
        assert _tile(ctx, "sessions") is None and _tile(ctx, "proposals") is None
        submitters = _tile(ctx, "submitters")
        assert (submitters["large"], submitters["priority"]) == (0, 60)


@pytest.mark.django_db
def test_U065_BB_04(mocker):
    ctx = _ctx(_event(date_to=FROM), mocker, today="2026-06-10")
    assert _no_date_tile(ctx)
    assert "running_day" not in ctx


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: priority 0 bị coi là 100", strict=True)
def test_U065_BB_05(mocker):
    plugin = {"large": "p", "priority": 0}
    ctx = _ctx(_event(), mocker, plugin_tiles=[plugin])
    assert ctx["tiles"][0] is plugin


@pytest.mark.django_db
@pytest.mark.parametrize(
    "today, day",
    [("2026-06-10", 1), ("2026-06-12", 3), ("2026-06-11", 2)],
    ids=["U065-BB-06", "U065-BB-07", "U065-BB-11"],
)
def test_dashboard_running_day(mocker, today, day):
    ctx = _ctx(_event(), mocker, today=today)
    assert (ctx["running_day"], ctx["running_day_total"]) == (day, 3)
    assert _no_date_tile(ctx)


@pytest.mark.django_db
def test_U065_BB_08(mocker):
    ctx = _ctx(_event(), mocker)
    assert _tile(ctx, "sessions") is None and _tile(ctx, "proposals") is None
    assert (_tile(ctx, "submitters")["large"], _tile(ctx, "submitters")["priority"]) == (0, 60)
    assert (_tile(ctx, "sent emails")["large"], _tile(ctx, "sent emails")["priority"]) == (0, 80)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "today, large, small",
    [("2026-06-08", 2, "days until event start"), ("2026-06-09", 1, "day until event start")],
    ids=["U065-BB-09", "U065-BB-10"],
)
def test_dashboard_until_start(mocker, today, large, small):
    ctx = _ctx(_event(), mocker, today=today)
    assert {"large": large, "small": small, "priority": 10} in [
        {**t, "small": str(t["small"])} for t in ctx["tiles"] if t["priority"] == 10
    ]
    assert "running_day" not in ctx


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large", strict=True)
def test_U065_BB_13(mocker):
    event = _event()
    SubmissionFactory(event=event, state="accepted")
    ctx = _ctx(event, mocker)
    tile = [t for t in ctx["tiles"] if t["priority"] == 55][0]
    assert tile["large"] == 1
    assert {str(x["label"]): x["color"] for x in tile["legend"]}["unconfirmed"] == "danger"
    assert str(tile["small"]) == "session"


@pytest.mark.django_db
def test_U065_BB_14(mocker):
    event = _event()
    SubmissionFactory(event=event, state="rejected")
    ctx = _ctx(event, mocker)
    tile = _tile(ctx, "proposal")
    assert (tile["large"], tile["priority"]) == (1, 60)
    assert {str(x["label"]): x["count"] for x in tile["legend"]} == {"accepted": 0, "rejected": 1}


@pytest.mark.django_db
def test_U065_BB_15(mocker):
    event = _event()
    make_published_schedule(event, 1)
    ctx = _ctx(event, mocker)
    tile = _tile(ctx, "speaker")
    assert tile["large"] == 1 and tile["priority"] == 56
    assert tile["url"] == event.orga_urls.speakers + "?role=speaker"
    assert _tile(ctx, "submitter") is None and _tile(ctx, "submitters") is None
