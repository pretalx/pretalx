"""V2-036 (EventDashboardView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): ngày hiện tại (today), số buổi đã lên lịch (talk_count), số bài được chấp nhận (accepted_count), số bài nộp (submission_count), số diễn giả (speaker_count), độ ưu tiên của ô plugin (priority)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): số ngày diễn ra sự kiện, quyền sửa cài đặt sự kiện (can_change_settings), trạng thái công khai của sự kiện (event.is_public)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace

import pytest

from pretalx.orga.views import dashboard as dashboard_views
from pretalx.orga.views.dashboard import EventDashboardView

PATCH = "pretalx.orga.views.dashboard."

FROM, TO = dt.date(2026, 6, 10), dt.date(2026, 6, 12)


def _event(
    *,
    public=True,
    date_from=FROM,
    date_to=TO,
    talk_count=0,
    accepted_count=0,
    confirmed_count=0,
    rejected_count=0,
    submission_count=0,
    pending_count=0,
    speaker_count=0,
    sent_mails=0,
):
    def filter_submissions(**kwargs):
        if kwargs.get("pending_state__isnull") is False:
            return SimpleNamespace(count=lambda: pending_count)
        mapping = {
            "accepted": accepted_count,
            "confirmed": confirmed_count,
            "rejected": rejected_count,
        }
        return SimpleNamespace(count=lambda: mapping.get(kwargs.get("state"), 0))

    return SimpleNamespace(
        is_public=public,
        date_from=date_from,
        date_to=date_to,
        cfp=SimpleNamespace(
            is_open=False,
            urls=SimpleNamespace(tracks="/cfp/tracks/", types="/cfp/types/"),
        ),
        orga_urls=SimpleNamespace(
            reviews="/orga/reviews/",
            submissions="/orga/submissions/",
            outbox="/orga/outbox/",
            speakers="/orga/speakers/",
            sent_mails="/orga/sent/",
        ),
        talks=SimpleNamespace(count=lambda: talk_count),
        submissions=SimpleNamespace(
            filter=filter_submissions,
            count=lambda: submission_count,
        ),
        speakers=SimpleNamespace(count=lambda: speaker_count),
        queued_mails=SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(count=lambda: sent_mails)
        ),
    )


def _ctx(
    event,
    mocker,
    today="2026-06-01",
    plugin_tiles=(),
    *,
    can_change_settings=True,
    submitter_count=0,
    mock_blockers=True,
):
    mocker.patch.object(EventDashboardView.__mro__[1], "get_context_data", return_value={})
    today_dt = dt.datetime.fromisoformat(f"{today}T12:00:00+00:00")
    mocker.patch(PATCH + "now", return_value=today_dt)
    mocker.patch(
        PATCH + "submitters_for_event",
        return_value=SimpleNamespace(count=lambda: submitter_count),
    )
    if mock_blockers:
        mocker.patch(PATCH + "activation_blockers", return_value=([], []))
    mocker.patch.object(EventDashboardView, "get_cfp_tiles", return_value=[])
    mocker.patch.object(EventDashboardView, "get_review_tiles", return_value=[])
    mocker.patch.object(EventDashboardView, "get_plugin_tiles", return_value=list(plugin_tiles))
    mocker.patch.object(EventDashboardView, "get_attention_items", return_value=[])

    view = EventDashboardView()
    view.request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(
            has_perm=lambda perm, ev: can_change_settings
            if perm == "event.update_event"
            else False
        ),
    )
    return view.get_context_data()


def _tile(ctx, small):
    found = [t for t in ctx["tiles"] if str(t.get("small")) == small]
    return found[0] if found else None


def _no_date_tile(ctx):
    return not any(
        "event start" in str(t.get("small")) or "event end" in str(t.get("small"))
        for t in ctx["tiles"]
    )


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def test_V2_036_BB_01(mocker):
    event = _event(
        public=False,
        talk_count=5,
        confirmed_count=5,
        accepted_count=0,
        submission_count=5,
        speaker_count=3,
    )
    blockers = mocker.patch(PATCH + "activation_blockers", return_value=(["b1"], []))
    plugin = {"large": "p", "priority": 20}
    ctx = _ctx(event, mocker, plugin_tiles=[plugin], mock_blockers=False)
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


def test_V2_036_BB_02(mocker):
    event = _event(
        public=True,
        talk_count=0,
        accepted_count=2,
        confirmed_count=1,
        submission_count=3,
    )
    plugin = {"large": "p"}
    ctx = _ctx(event, mocker, today="2026-06-11", plugin_tiles=[plugin])
    assert (ctx["running_day"], ctx["running_day_total"]) == (2, 3)
    assert _no_date_tile(ctx)
    sessions = _tile(ctx, "sessions")
    assert sessions["large"] == 3
    assert {str(x["label"]): x["color"] for x in sessions["legend"]}["unconfirmed"] == "danger"
    assert ctx["activation_blockers"] == []
    assert ctx["tiles"][-1] is plugin


@pytest.mark.parametrize(
    "today, large, small",
    [("2026-06-20", 8, "days since event end")],
    ids=["V2-036-BB-03"],
)
def test_dashboard_since_end(mocker, today, large, small):
    ctx = _ctx(_event(), mocker, today=today)
    assert {"large": large, "small": small, "priority": 80} in [
        {**t, "small": str(t["small"])}
        for t in ctx["tiles"]
        if t["priority"] == 80 and "url" not in t
    ]
    assert "running_day" not in ctx
    if today == "2026-06-20":
        assert _tile(ctx, "sessions") is None and _tile(ctx, "proposals") is None
        submitters = _tile(ctx, "submitters")
        assert (submitters["large"], submitters["priority"]) == (0, 60)


def test_V2_036_BB_04(mocker):
    ctx = _ctx(_event(date_to=FROM), mocker, today="2026-06-10")
    assert _no_date_tile(ctx)
    assert "running_day" not in ctx


# NGHI LỖI: priority 0 bị coi là 100
def test_V2_036_BB_05(mocker):
    plugin = {"large": "p", "priority": 0}
    ctx = _ctx(_event(), mocker, plugin_tiles=[plugin])
    assert ctx["tiles"][0] is plugin


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "today, day",
    [("2026-06-10", 1), ("2026-06-12", 3), ("2026-06-11", 2)],
    ids=["V2-036-BB-06", "V2-036-BB-07", "V2-036-BB-11"],
)
def test_dashboard_running_day(mocker, today, day):
    ctx = _ctx(_event(), mocker, today=today)
    assert (ctx["running_day"], ctx["running_day_total"]) == (day, 3)
    assert _no_date_tile(ctx)


def test_V2_036_BB_08(mocker):
    ctx = _ctx(_event(), mocker)
    assert _tile(ctx, "sessions") is None and _tile(ctx, "proposals") is None
    assert (_tile(ctx, "submitters")["large"], _tile(ctx, "submitters")["priority"]) == (0, 60)
    assert (_tile(ctx, "sent emails")["large"], _tile(ctx, "sent emails")["priority"]) == (0, 80)


@pytest.mark.parametrize(
    "today, large, small",
    [("2026-06-13", 1, "day since event end")],
    ids=["V2-036-BB-12"],
)
def test_dashboard_since_end_bva(mocker, today, large, small):
    ctx = _ctx(_event(), mocker, today=today)
    assert {"large": large, "small": small, "priority": 80} in [
        {**t, "small": str(t["small"])}
        for t in ctx["tiles"]
        if t["priority"] == 80 and "url" not in t
    ]
    assert "running_day" not in ctx
    if today == "2026-06-20":
        assert _tile(ctx, "sessions") is None and _tile(ctx, "proposals") is None
        submitters = _tile(ctx, "submitters")
        assert (submitters["large"], submitters["priority"]) == (0, 60)


@pytest.mark.parametrize(
    "today, large, small",
    [("2026-06-08", 2, "days until event start"), ("2026-06-09", 1, "day until event start")],
    ids=["V2-036-BB-09", "V2-036-BB-10"],
)
def test_dashboard_until_start(mocker, today, large, small):
    ctx = _ctx(_event(), mocker, today=today)
    assert {"large": large, "small": small, "priority": 10} in [
        {**t, "small": str(t["small"])} for t in ctx["tiles"] if t["priority"] == 10
    ]
    assert "running_day" not in ctx


# NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large
def test_V2_036_BB_13(mocker):
    event = _event(talk_count=0, accepted_count=1, submission_count=1)
    ctx = _ctx(event, mocker)
    tile = [t for t in ctx["tiles"] if t["priority"] == 55][0]
    assert tile["large"] == 1
    assert {str(x["label"]): x["color"] for x in tile["legend"]}["unconfirmed"] == "danger"
    assert str(tile["small"]) == "session"


def test_V2_036_BB_14(mocker):
    event = _event(rejected_count=1, submission_count=1)
    ctx = _ctx(event, mocker)
    tile = _tile(ctx, "proposal")
    assert (tile["large"], tile["priority"]) == (1, 60)
    assert {str(x["label"]): x["count"] for x in tile["legend"]} == {
        "accepted": 0,
        "rejected": 1,
    }


def test_V2_036_BB_15(mocker):
    event = _event(speaker_count=1, talk_count=1, confirmed_count=1, submission_count=1)
    ctx = _ctx(event, mocker)
    tile = _tile(ctx, "speaker")
    assert tile["large"] == 1 and tile["priority"] == 56
    assert tile["url"] == event.orga_urls.speakers + "?role=speaker"
    assert _tile(ctx, "submitter") is None and _tile(ctx, "submitters") is None


def test_V2_036_BB_16(mocker):
    event = _event(talk_count=1, confirmed_count=1, accepted_count=0, submission_count=1)
    ctx = _ctx(event, mocker)
    tile = _tile(ctx, "session")
    assert tile["large"] == 1 and tile["priority"] == 55
    assert {str(x["label"]): (x["count"], x["color"]) for x in tile["legend"]} == {
        "confirmed": (1, "success"),
        "unconfirmed": (0, "neutral"),
    }


def test_V2_036_BB_17(mocker):
    plugin = {"large": "p", "priority": 1}
    ctx = _ctx(_event(), mocker, plugin_tiles=[plugin])
    assert ctx["tiles"][0] is plugin
