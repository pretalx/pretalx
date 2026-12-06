# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-036` (`EventDashboardView.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_036_EventDashboardView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày hiện tại (today) | Ngày (bước nhảy 1 ngày) | 2026-06-11 | Với sự kiện 2026-06-10..2026-06-12: mốc đầu (06-09, 06-10, 06-11), mốc cuối (06-11, 06-12, 06-13) |
| Số buổi đã lên lịch (talk_count) | Số lượng phần tử (bước nhảy 1) | 5 buổi | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số bài được chấp nhận (accepted_count) | Số lượng phần tử (bước nhảy 1) | 2 bài | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số bài nộp (submission_count) | Số lượng phần tử (bước nhảy 1) | 5 bài | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số diễn giả (speaker_count) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Độ ưu tiên của ô plugin (priority) | Số nguyên (bước nhảy 1) | 20 | Mốc đầu 0 (thang 0..100): 0, 1 (không xét < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Số ngày diễn ra sự kiện, Quyền sửa cài đặt sự kiện (can_change_settings), Trạng thái công khai của sự kiện (event.is_public).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Ngày hiện tại (today) | P1: Trước ngày bắt đầu sự kiện → ô đếm ngược; P2: Trong thời gian diễn ra sự kiện; P3: Sau ngày kết thúc → ô đếm ngày đã qua | — |
| Số ngày diễn ra sự kiện | P1: Sự kiện nhiều ngày (date_to > date_from) → có running_day; P2: Sự kiện 1 ngày (date_to == date_from) → không có running_day | — |
| Số buổi đã lên lịch (talk_count) | P1: Có ít nhất 1 buổi (>= 1) → hiện ô sessions theo talk_count; P2: Bằng 0 | — |
| Số bài được chấp nhận (accepted_count) | P1: Có ít nhất 1 bài (>= 1) → hiện ô sessions và chú giải unconfirmed màu danger; P2: Bằng 0 | — |
| Số bài nộp (submission_count) | P1: Bằng 0 → không hiện ô proposals; P2: Có ít nhất 1 bài (>= 1) → hiện ô proposals | — |
| Số diễn giả (speaker_count) | P1: Có ít nhất 1 diễn giả (>= 1) → hiện ô speakers; P2: Bằng 0 → hiện ô submitters | — |
| Quyền sửa cài đặt sự kiện (can_change_settings) | P1: Có quyền (True); P2: Không có quyền (False) | — |
| Trạng thái công khai của sự kiện (event.is_public) | P1: Chưa công khai (False) → tính activation_blockers khi có quyền sửa; P2: Đã công khai (True) → activation_blockers rỗng | — |
| Độ ưu tiên của ô plugin (priority) | P1: Số nguyên dương (> 0); P2: Thiếu hoặc None → xếp như 100 | P3: Bằng 0 (bị biểu thức 'or 100' xếp như 100) |

## 3. Bảng Test Case Hộp đen hợp nhất (17 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-036-BB-01` | Phân hoạch | today: P1; số ngày: P1; talk_count: P1; accepted_count: P2; submission_count: P2; speaker_count: P1; can_change_settings: P1; is_public: P1; priority: P1 | event 2026-06-10..06-12 chưa công khai; today=2026-06-01; 5 talk đã lên lịch (confirmed 5, accepted 0), 5 bài nộp; 3 diễn giả; có quyền sửa; ô plugin priority 20 | GET dashboard event | Ô đếm ngược large 9 priority 10; ô sessions large 5 priority 55 (unconfirmed 0 neutral, confirmed 5 success); ô proposals large 5 priority 60; ô speakers large 3 priority 56; có activation_blockers; các ô sắp tăng dần theo priority | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-02` | Phân hoạch | today: P2; số ngày: P1; talk_count: P2; accepted_count: P1; is_public: P2; priority: P2 | event 06-10..06-12 đã công khai; today=2026-06-11; talk_count 0, accepted 2, confirmed 1; ô plugin không có priority | GET dashboard event | running_day==2; running_day_total==3; không có ô đếm ngược/đã qua; ô sessions large 3 (accepted+confirmed), unconfirmed màu danger; activation_blockers==[]; ô plugin xếp cuối (100) | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-03` | Phân hoạch | today: P3; talk_count: P2; accepted_count: P2; submission_count: P1; speaker_count: P2 | event 06-10..06-12; today=2026-06-20; không có bài nộp, không diễn giả | GET dashboard event | Ô {'large':8,'small':'days since event end','priority':80}; không có ô sessions/proposals; có ô submitters (large 0, priority 60) | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-04` | Phân hoạch | today: P2; số ngày: P2 | sự kiện 1 ngày date_from=date_to=2026-06-10; today=2026-06-10 | GET dashboard event | Không có ô đếm ngược/đã qua; không có khóa running_day | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-05` | Biên | priority: mốc biên 0 (P3) | ô plugin có priority 0 | GET dashboard event | Mong đợi ô priority 0 đứng đầu; thực tế xếp như 100 do 'tile.get("priority") or 100' [NGHI LỖI: priority 0 bị coi là 100] | Fail (NGHI LỖI: priority 0 bị coi là 100) | **Fail** |
| `V2-036-BB-06` | Biên | today: mốc đầu 2026-06-10 (date_from) | event 06-10..06-12; today=2026-06-10 | GET dashboard event | Không có ô đếm ngược; running_day==1; running_day_total==3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-07` | Biên | today: mốc cuối 2026-06-12 (date_to) | event 06-10..06-12; today=2026-06-12 | GET dashboard event | running_day==3; không có ô 'since end' | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-08` | Biên | talk_count: 0; accepted_count: 0; submission_count: 0; speaker_count: 0 | event không có bài nộp nào; 0 thư đã gửi | GET dashboard event | Không có ô sessions/proposals; có ô submitters (large 0, priority 60) và ô 'sent emails' large 0 priority 80 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-09` | Cận biên | today: 2026-06-08 (date_from - 2) | today=2026-06-08 | GET dashboard event | Ô {'large':2,'small':'days until event start','priority':10}; không có running_day | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-10` | Cận biên | today: cận biên dưới 2026-06-09 (date_from - 1) | today=2026-06-09 | GET dashboard event | Ô large 1, small số ít 'day until event start' | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-11` | Cận biên | today: cận biên trên/giữa 2026-06-11 (date_from + 1 / date_to - 1) | today=2026-06-11 | GET dashboard event | running_day==2; running_day_total==3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-12` | Cận biên | today: cận biên trên 2026-06-13 (date_to + 1) | today=2026-06-13 | GET dashboard event | Ô {'large':1,'small':'day since event end','priority':80}; không có running_day | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-13` | Cận biên | accepted_count: 1 (talk_count=0) | talk_count 0; accepted 1; confirmed 0 | GET dashboard event | Ô sessions large 1; unconfirmed màu danger; mong đợi small 'session' số ít, thực tế 'sessions' vì ngettext dùng talk_count=0 [NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large] | Fail (NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large) | **Fail** |
| `V2-036-BB-14` | Cận biên | submission_count: 1 | 1 bài nộp trạng thái rejected | GET dashboard event | Ô proposals large 1 priority 60; chú giải accepted 0, rejected 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-15` | Cận biên | speaker_count: 1 | 1 diễn giả có buổi được lên lịch | GET dashboard event | Ô speakers large 1, url speakers + '?role=speaker', priority 56; không có ô submitters | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-16` | Cận biên | talk_count: 1 (accepted_count=0) | 1 buổi đã lên lịch (confirmed 1, accepted 0) | GET dashboard event | Ô session large 1 priority 55; chú giải confirmed 1 (success), unconfirmed 0 (neutral) | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-17` | Cận biên | priority: cận biên trên 1 | ô plugin có priority 1 | GET dashboard event | Ô plugin priority 1 đứng đầu danh sách tiles | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_036_EventDashboardView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_036_EventDashboardView_get_context_data.py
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
```
