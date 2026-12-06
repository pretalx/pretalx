# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-008` (`ScheduleData.data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/interfaces/exporters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_008_ScheduleData_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`: sự kiện 3 ngày từ `2026-06-10` đến `2026-06-12`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngày của sự kiện | Số nguyên (bước nhảy 1) | 3 ngày | 0 ngày (cận dưới), 1 ngày (biên tối thiểu), 2 ngày (cận trên) |
| Giờ bắt đầu cục bộ của bài trình bày | Ngày giờ (bước nhảy 1 giây) | 2026-06-11 10:00:00 | 2026-06-11 02:59:00 (cận dưới), 2026-06-11 03:00:00 (biên chuyển ngày), 2026-06-11 03:01:00 (cận trên) |
| Ngày của bài trình bày | Ngày (bước nhảy 1 ngày) | 2026-06-11 | 2026-06-09 (cận dưới min), 2026-06-10 (biên min), 2026-06-11 (cận trên min và cận dưới max), 2026-06-12 (biên max), 2026-06-13 (cận trên max) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ lấy bài chưa công khai, Bộ lọc bài trình bày, Cờ tải trước tài liệu đính kèm, Cờ tải trước nhãn bài nộp, Cờ tính năng đăng ký tham dự, Thời gian bắt đầu của khung giờ, Phòng của khung giờ, Bài nộp gắn với khung giờ, Cờ hiển thị giờ nghỉ giải lao, Thứ tự sắp xếp phòng.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngày của sự kiện | P1: Đúng 1 ngày; P2: Nhiều ngày (từ 2 ngày trở lên) | I1: 0 ngày (ngày kết thúc trước ngày bắt đầu) |
| Giờ bắt đầu cục bộ của bài trình bày | P1: Từ 03:00 trở đi; P2: Trước 03:00 ở ngày sau ngày đầu (gán về ngày trước); P3: Trước 03:00 tại ngày đầu (giữ nguyên) | — |
| Ngày của bài trình bày | P1: Nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc sự kiện | I1: Trước ngày bắt đầu sự kiện; I2: Sau ngày kết thúc sự kiện |
| Cờ lấy bài chưa công khai (with_accepted) | P1: Bật (lấy mọi khung giờ); P2: Tắt (chỉ lấy khung giờ hiển thị) | — |
| Bộ lọc bài trình bày (talks_filter) | P1: Không lọc (None); P2: Có biểu thức lọc Q(...) | — |
| Cờ tải trước tài liệu đính kèm (with_resources) | P1: Bật (True); P2: Tắt (False) | — |
| Cờ tải trước nhãn bài nộp (with_tags) | P1: Bật (True); P2: Tắt (False) | — |
| Cờ tính năng đăng ký tham dự (attendee_signup) | P1: Bật (True); P2: Tắt (False) | — |
| Thời gian bắt đầu của khung giờ (talk.start) | P1: Có giá trị ngày giờ | I1: Trống (None nên bị bỏ qua) |
| Phòng của khung giờ (talk.room) | P1: Có phòng | I1: Trống (None nên bị bỏ qua) |
| Bài nộp gắn với khung giờ (talk.submission) | P1: Có bài nộp; P2: Không có bài nộp (khung giờ nghỉ giải lao) | — |
| Cờ hiển thị giờ nghỉ giải lao (with_breaks) | P1: Bật (True); P2: Tắt (False) | — |
| Thứ tự sắp xếp phòng (room.position) | P1: Có số thứ tự; P2: Trống (sắp theo mã phòng id) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (18 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-008-BB-01` | Phân hoạch | Số ngày: P2; with_accepted: P2; talks_filter: P1; with_resources: P1; with_tags: P1; attendee_signup: P1; talk.start: P1; talk.room: P1; talk.submission: P1; Giờ bắt đầu: P1; Ngày bài trình bày: P1; room.position: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup bật; Room A position=2 (id 5), Room B position=None (id 1); T1 hiển thị 06-10 10:00-11:00 room A; T2 hiển thị 06-10 14:00-15:00 room B; talk ẩn H 06-10 12:00 room A | ScheduleData(event, schedule, with_accepted=False, with_resources=True, with_tags=True).data | 3 phần tử index 1..3; ngày 1 rooms theo thứ tự [B (key 1), A (key 2)]; A talks [T1], B talks [T2]; H không xuất hiện; first_start=10:00, last_end=15:00 (local) | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-02` | Phân hoạch | Số ngày: P2; with_accepted: P1; talks_filter: P2; with_resources: P2; with_tags: P2; attendee_signup: P2; talk.submission: P2; with_breaks: P1; Giờ bắt đầu: P2; room.position: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup tắt; Room R1 (position None), R2; talk ẩn H 06-10 10:00 R1; break 06-10 12:00 R1; T3 local 2026-06-11 02:59 R1; T4 06-10 10:00 R2 | ScheduleData(event, schedule, with_accepted=True, with_breaks=True, with_resources=False, with_tags=False, talks_filter=Q(room=R1)).data | Ngày 1 (2026-06-10) chỉ có room R1 với talks [H, break, T3] (T3 gán về ngày trước); R2/T4 không xuất hiện | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-03` | Phân hoạch | Số ngày: P1; Giờ bắt đầu: P3 | Event date_from=date_to=2026-06-10, tz Europe/Berlin | Talk local 2026-06-10 01:00 (tại date_from); data | Đúng 1 phần tử index 1; talk giữ ở ngày 2026-06-10 | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-04` | Phân hoạch | talk.start: I1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Slot start=None (có submission, room) | Slot bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-05` | Phân hoạch | talk.room: I1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Slot room=None (có submission, start 06-10 10:00) | Slot bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-06` | Phân hoạch | talk.submission: P2; with_breaks: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; Break 12:00 ngày 1 | with_breaks=False | Break không có | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-07` | Biên | Số ngày của sự kiện: 3 ngày (nom) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; không talk | ScheduleData(event, schedule).data | 3 phần tử index 1..3; ngày 1 start=2026-06-10 04:00+02:00, end=2026-06-11 03:59+02:00; rooms []; first_start/last_end None | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-08` | Cận biên | Số ngày của sự kiện: 0 ngày (cận dưới B - 1) | Event date_from=2026-06-10, date_to=2026-06-09 | data | Danh sách ngày rỗng ([]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-09` | Biên | Số ngày của sự kiện: 1 ngày (biên B) | date_from=date_to=2026-06-10 | data | Đúng 1 phần tử index 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-10` | Cận biên | Số ngày của sự kiện: 2 ngày (cận trên B + 1) | Event date_from=2026-06-10, date_to=2026-06-11 | data | Đúng 2 phần tử index 1, 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-11` | Cận biên | Giờ bắt đầu cục bộ: 02:59 ngày 2 (cận dưới) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 02:59; data | Gán về ngày 2026-06-10 (index 1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-12` | Biên | Giờ bắt đầu cục bộ: 03:00 ngày 2 (biên) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 03:00; data | Đặc tả hợp lý: thuộc ngày 1 (vì ngày 1 end=06-11 03:59, DAY_START_HOUR=4); thực tế gán ngày 2 [NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00–03:59 rơi vào ngày sau] | Fail (NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00 rơi vào ngày sau) | **Fail** |
| `V2-008-BB-13` | Cận biên | Giờ bắt đầu cục bộ: 03:01 ngày 2 (cận trên) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 03:01; data | Đặc tả hợp lý: thuộc ngày 1 (trước 04:00); thực tế gán ngày 2026-06-11 (index 2) [NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00–03:59 rơi vào ngày sau] | Fail (NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:01 rơi vào ngày sau) | **Fail** |
| `V2-008-BB-14` | Cận biên | Ngày của bài trình bày: 2026-06-09 (cận dưới min, vùng I1) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-09 10:00; data | Bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-15` | Biên | Ngày của bài trình bày: 2026-06-10 (biên min) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-10 10:00; data | Có trong ngày index 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-16` | Cận biên | Ngày của bài trình bày: 2026-06-11 (cận trên min và cận dưới max) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-11 10:00; data | Có trong ngày index 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-17` | Biên | Ngày của bài trình bày: 2026-06-12 (biên max) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-12 10:00; data | Có trong ngày index 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-008-BB-18` | Cận biên | Ngày của bài trình bày: 2026-06-13 (cận trên max, vùng I2) | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-13 10:00; data | Bị bỏ qua (không có day_data) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_008_ScheduleData_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_008_ScheduleData_data.py
"""V2-008 (ScheduleData.data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số ngày event (date_to - date_from + 1), talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from), ngày của talk so với khoảng event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.with_accepted, self.talks_filter, with_resources / with_tags / flag attendee_signup, talk.start / talk.room, talk.submission & with_breaks, room.position
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from itertools import count
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from django.db.models import Q
from pretalx.schedule.enums import SlotType
from pretalx.schedule.interfaces import exporters
from pretalx.schedule.interfaces.exporters import ScheduleData

BERLIN = ZoneInfo("Europe/Berlin")
_PK_SEQ = count(1)


def B(day, h, m=0, s=0):
    return dt.datetime(2026, 6, day, h, m, s, tzinfo=BERLIN)


class _DummyTalkQuery:
    def __init__(self, talks):
        self._talks = list(talks)

    def all(self):
        return self

    def filter(self, *args, **kwargs):
        items = list(self._talks)
        if "is_visible" in kwargs:
            items = [t for t in items if t.is_visible is kwargs["is_visible"]]
        for arg in args:
            if isinstance(arg, Q):
                for key, val in arg.children:
                    if key == "room":
                        items = [t for t in items if t.room is val]
        return _DummyTalkQuery(items)

    def select_related(self, *fields):
        return self

    def with_sorted_speakers(self):
        return self

    def order_by(self, *fields):
        return self

    def prefetch_related(self, *fields):
        return self

    def __iter__(self):
        return iter(self._talks)


def _event(date_to=12, feature_flags=None):
    flags = feature_flags or {}
    date_from = dt.date(2026, 6, 10)
    ev = SimpleNamespace(
        tz=BERLIN,
        timezone="Europe/Berlin",
        date_from=date_from,
        date_to=dt.date(2026, 6, date_to),
        datetime_from=dt.datetime.combine(date_from, dt.time(0, 0), tzinfo=BERLIN),
        get_feature_flag=lambda name: flags.get(name, False),
    )
    ev.wip_schedule = SimpleNamespace(event=ev, talks=_DummyTalkQuery([]))
    return ev


def _room(*, room_id=None, position=None, name=None):
    rid = room_id if room_id is not None else next(_PK_SEQ)
    return SimpleNamespace(
        id=rid,
        uuid=f"room-uuid-{rid}",
        name=name or f"Room {rid}",
        description="",
        position=position,
    )


def _slot(event, room, start, end=None, *, submission="new", is_visible=True, slot_type=None):
    if submission == "new":
        submission = SimpleNamespace(pk=next(_PK_SEQ), state="confirmed")
    actual_end = end or (start + dt.timedelta(hours=1) if start else None)
    slot = SimpleNamespace(
        pk=next(_PK_SEQ),
        submission=submission,
        room=room,
        start=start,
        local_start=start.astimezone(event.tz) if start else None,
        local_end=actual_end.astimezone(event.tz) if actual_end else None,
        is_visible=is_visible,
        slot_type=slot_type,
    )
    event.wip_schedule.talks._talks.append(slot)
    return slot


def _days(data):
    return [
        (day["index"], [(r["id"], [t.pk for t in r["talks"]]) for r in day["rooms"]])
        for day in data
    ]


def _day_index_of(data, slot):
    for day in data:
        for room in day["rooms"]:
            if slot in room["talks"]:
                return day["index"]
    return None


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_008_BB_01(monkeypatch):
    monkeypatch.setattr(exporters, "annotate_slot_signup_status", lambda qs: qs)
    event = _event(feature_flags={"attendee_signup": True})
    room_a = _room(room_id=5, position=2, name="A")
    room_b = _room(room_id=1, position=None, name="B")
    t1 = _slot(event, room_a, B(10, 10), B(10, 11))
    t2 = _slot(event, room_b, B(10, 14), B(10, 15))
    _slot(event, room_a, B(10, 12), is_visible=False)
    exporter = ScheduleData(event.wip_schedule, with_accepted=False, with_tags=True)
    exporter.with_resources = True
    data = list(exporter.data)
    assert [d["index"] for d in data] == [1, 2, 3]
    assert _days(data)[0] == (1, [(room_b.id, [t2.pk]), (room_a.id, [t1.pk])])
    assert data[0]["first_start"] == B(10, 10)
    assert data[0]["last_end"] == B(10, 15)


def test_V2_008_BB_02():
    event = _event(feature_flags={"attendee_signup": False})
    r1 = _room(position=None)
    r2 = _room()
    h = _slot(event, r1, B(10, 10), is_visible=False)
    brk = _slot(event, r1, B(10, 12), submission=None, slot_type=SlotType.BREAK)
    t3 = _slot(event, r1, B(11, 2, 59))
    _slot(event, r2, B(10, 10))
    exporter = ScheduleData(
        event.wip_schedule,
        with_accepted=True,
        with_breaks=True,
        with_tags=False,
        talks_filter=Q(room=r1),
    )
    data = list(exporter.data)
    assert _days(data)[0] == (1, [(r1.id, [h.pk, brk.pk, t3.pk])])
    assert all(day["rooms"] == [] for day in data[1:])


def test_V2_008_BB_03():
    event = _event(date_to=10)
    talk = _slot(event, _room(), B(10, 1))
    data = list(ScheduleData(event.wip_schedule).data)
    assert [d["index"] for d in data] == [1]
    assert _day_index_of(data, talk) == 1


@pytest.mark.parametrize(
    "case",
    ["no_start", "no_room", "break_without_flag"],
    ids=["V2-008-BB-04", "V2-008-BB-05", "V2-008-BB-06"],
)
def test_schedule_data_skips_slot(case):
    event = _event()
    room = _room()
    if case == "no_start":
        slot = _slot(event, room, None)
    elif case == "no_room":
        slot = _slot(event, None, B(10, 10))
    else:
        slot = _slot(event, room, B(10, 12), submission=None, slot_type=SlotType.BREAK)
    data = list(ScheduleData(event.wip_schedule, with_breaks=False).data)
    assert _day_index_of(data, slot) is None


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_008_BB_07():
    event = _event()
    data = list(ScheduleData(event.wip_schedule).data)
    assert [d["index"] for d in data] == [1, 2, 3]
    assert data[0]["start"] == B(10, 4)
    assert data[0]["end"] == B(11, 3, 59)
    assert data[0]["rooms"] == []
    assert data[0]["first_start"] is None and data[0]["last_end"] is None


@pytest.mark.parametrize(
    "date_to, indexes",
    [(9, []), (10, [1]), (11, [1, 2])],
    ids=["V2-008-BB-08", "V2-008-BB-09", "V2-008-BB-10"],
)
def test_schedule_data_day_count(date_to, indexes):
    event = _event(date_to=date_to)
    assert [d["index"] for d in ScheduleData(event.wip_schedule).data] == indexes


@pytest.mark.parametrize(
    "start, expected_index",
    [
        # NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00 rơi vào ngày sau
        (B(11, 3, 0), 1),
        (B(10, 10), 1),
        (B(11, 10), 2),
        (B(12, 10), 3),
        (B(11, 2, 59), 1),
        # NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:01 rơi vào ngày sau
        (B(11, 3, 1), 1),
        (B(9, 10), None),
        (B(13, 10), None),
    ],
    ids=[
        "V2-008-BB-12",
        "V2-008-BB-15",
        "V2-008-BB-16",
        "V2-008-BB-17",
        "V2-008-BB-11",
        "V2-008-BB-13",
        "V2-008-BB-14",
        "V2-008-BB-18",
    ],
)
def test_schedule_data_day_assignment(start, expected_index):
    event = _event()
    talk = _slot(event, _room(), start)
    assert _day_index_of(ScheduleData(event.wip_schedule).data, talk) == expected_index
```
