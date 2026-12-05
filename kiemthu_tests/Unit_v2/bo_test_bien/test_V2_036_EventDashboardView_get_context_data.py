"""V2-036 (EventDashboardView.get_context_data) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: ngày hôm nay so với event.date_from/date_to, Input [self] → talk_count / accepted_count / confirmed_count, Input [self] → submission_count, Input [self] → speaker_count, priority của tile (sắp xếp) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U065 (EventDashboardView.get_context_data) — Bộ test Biên & Cận biên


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


from tests.factories import EventFactory, TeamFactory, UserFactory


from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")


@pytest.fixture
def orga_user(event):
    return make_orga_user(event)


@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


PATCH = "pretalx.orga.views.dashboard."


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
@pytest.mark.parametrize('today, day', [('2026-06-10', 1), ('2026-06-12', 3), ('2026-06-11', 2)], ids=['U065-BB-06', 'U065-BB-07', 'U065-BB-11'])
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
@pytest.mark.parametrize('today, large, small', [('2026-06-13', 1, 'day since event end')], ids=['U065-BB-12'])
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
