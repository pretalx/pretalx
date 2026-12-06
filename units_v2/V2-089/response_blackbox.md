# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-089` (`TalkUpdate.patch`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_089_TalkUpdate_patch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Talk (wip slot theo pk) | K1: tồn tại | K2: không tồn tại (None) |
| Data['start'] | S1: ISO hợp lệ → move; S2: thiếu/rỗng → unschedule | S3: chuỗi sai định dạng |
| Data['room'] / talk.room | R1: room visible (từ data hoặc talk.room) | R2: không có room (data và talk.room đều None); R3: room hidden |
| Data['end'] / data['duration'] | D1: end ISO; D2: duration số; D3: cả hai thiếu | D4: duration không phải số |
| Talk.submission | B1: None (break) ; B2: có submission | — |
| Data['title'] (với break) | L1: chuỗi khác rỗng → cập nhật description; L2: ''/thiếu → giữ nguyên | — |
| Event.cfp.request_availabilities | V1: True; V2: False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-089-BB-01` | Phân hoạch | talk: K1; start: S1; room: R1 (data.room); end/duration: D3; talk.submission: B2; request_availabilities: V1 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; room R3 (pk=8) visible; cfp.request_availabilities=True | PATCH /talks/7/ {'start':'2026-12-10T11:00:00+01:00','room':8,'title':'X'} | move_slot: T.room=R3, start=11:00, end/duration None; title 'X' bị bỏ qua (talk có submission, JSON title = str(ABC.title)); get_talk_warnings gọi với with_speakers=True; 200 JSON serialize_slot room=8, start iso, warnings list; task apply_async được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-02` | Phân hoạch | talk: K1; start: S1; room: R1 (talk.room); end/duration: D2; talk.submission: B1; title: L1; request_availabilities: V2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1; cfp.request_availabilities=False | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','duration':'45','title':'Lunch'} | move_slot giữ room R1, start 15:00, duration=45 → B.end=15:45; B.description='Lunch' được lưu (update_fields description, updated); get_talk_warnings với with_speakers=False; 200 JSON title 'Lunch' | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-03` | Phân hoạch | talk: K1; start: S1; room: R1 (talk.room); end/duration: D1; talk.submission: B1; title: L2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; slot break B (pk=9) description 'Coffee' ở R1 | PATCH /talks/9/ {'start':'2026-12-10T15:00:00+01:00','end':'2026-12-10T16:00:00+01:00','title':''} | B.start=15:00, B.end=16:00; description giữ 'Coffee'; 200 JSON title 'Coffee' | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-04` | Phân hoạch | talk: K1; start: S2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ body {} | unschedule_slot(T): T.start=None, T.room=None; 200 JSON serialize_slot với start=None; apply_async task được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-05` | Phân hoạch | talk: K2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/99999/ {'start':'...'} | Mong đợi 404. Thực tế talk=None → AttributeError (talk.room / unschedule_slot(None)) → 500 nếu qua được kiểm tra quyền [NGHI LỖI: không kiểm tra talk None] | Fail (NGHI LỖI: không kiểm tra talk None -> AttributeError) | **Fail** |
| `V2-089-BB-06` | Phân hoạch | start: S3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'abc'} | Mong đợi 400. Thực tế dt.datetime.fromisoformat('abc') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | Fail (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | **Fail** |
| `V2-089-BB-07` | Phân hoạch | room: R2 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; T.room=None | {'start':'2026-12-10T12:00:00+01:00'} | 400 {'error': 'Room unavailable.'}; T không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-08` | Phân hoạch | room: R3 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00; R2 (pk=6) hidden | {'start':'2026-12-10T12:00:00+01:00','room':6} | 400 {'error': 'Room unavailable.'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-089-BB-09` | Phân hoạch | end/duration: D4 | user orga quyền schedule.update_talkslot; event E; room R1 (pk=5) visible; talk slot T (pk=7) của submission ABC ở R1 10:00 | PATCH /talks/7/ {'start':'2026-12-10T12:00:00+01:00','duration':'x'} | Mong đợi 400. Thực tế int('x') → ValueError → 500 [NGHI LỖI: không validate đầu vào] | Fail (NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400) | **Fail** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_089_TalkUpdate_patch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_089_TalkUpdate_patch.py
"""V2-089 (TalkUpdate.patch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, request, event, pk] → talk (wip slot theo pk), data['start'], data['room'] / talk.room, data['end'] / data['duration'], Input [self, request, event, pk] → talk.submission, data['title'] (với break), event.cfp.request_availabilities
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import json
from types import SimpleNamespace

import pytest
from django.http import Http404
from django.test import RequestFactory
from i18nfield.strings import LazyI18nString

from pretalx.orga.views.schedule import TalkUpdate

_rf = RequestFactory()
UTC = dt.timezone.utc
V = "pretalx.orga.views.schedule."


def at(h, m=0):
    return dt.datetime(2026, 12, 10, h, m, tzinfo=UTC)


class _FakeRoomQuery:
    def __init__(self, rooms):
        self._rooms = list(rooms)

    def visible(self):
        return _FakeRoomQuery([r for r in self._rooms if not r.hidden])

    def filter(self, pk=None, **kwargs):
        return _FakeRoomQuery([r for r in self._rooms if r.pk == pk])

    def first(self):
        return self._rooms[0] if self._rooms else None


class _FakeTalkQuery:
    def __init__(self, talks):
        self._talks = list(talks)

    def with_display_data(self):
        return self

    def with_sorted_speakers(self):
        return self

    def filter(self, pk=None, **kwargs):
        return _FakeTalkQuery([t for t in self._talks if t.pk == pk])

    def first(self):
        return self._talks[0] if self._talks else None


class _FakeTalkSlot:
    def __init__(
        self,
        *,
        pk,
        schedule,
        submission=None,
        room=None,
        start=None,
        end=None,
        description="",
        slot_type="talk",
    ):
        self.pk = pk
        self.id = pk
        self.schedule = schedule
        self.submission = submission
        self.room = room
        self.start = start
        self.end = end
        self.description = (
            description if isinstance(description, LazyI18nString) else LazyI18nString(description)
        )
        self.slot_type = slot_type
        self.updated = dt.datetime(2026, 12, 10, 0, 0, tzinfo=UTC)

    @property
    def room_id(self):
        return self.room.pk if self.room else None

    @property
    def duration(self):
        if self.start and self.end:
            return int((self.end - self.start).total_seconds() // 60)
        return self.submission.get_duration() if self.submission else None

    @property
    def local_start(self):
        return self.start

    @property
    def local_end(self):
        return self.end

    def save(self, update_fields=None):
        return None


class _FakeSchedule:
    def __init__(self, pk=1):
        self.pk = pk
        self._talks = []

    @property
    def talks(self):
        return _FakeTalkQuery(self._talks)


class _FakeEvent:
    def __init__(self, slug="conf"):
        self.slug = slug
        self.cfp = SimpleNamespace(request_availabilities=True)
        self.wip_schedule = _FakeSchedule(pk=1)
        self._rooms = []
        self._next_pk = 1

    @property
    def rooms(self):
        return _FakeRoomQuery(self._rooms)

    def next_pk(self):
        pk = self._next_pk
        self._next_pk += 1
        return pk


def _add_room(ev, *, hidden=False):
    room = SimpleNamespace(pk=ev.next_pk(), event=ev, hidden=hidden, name="Room")
    ev._rooms.append(room)
    return room


@pytest.fixture
def ev():
    return _FakeEvent()


@pytest.fixture
def user():
    return SimpleNamespace(pk=1, is_authenticated=True)


@pytest.fixture
def room(ev):
    return _add_room(ev)


@pytest.fixture
def task(mocker):
    return mocker.patch(V + "task_update_unreleased_schedule_changes")


@pytest.fixture(autouse=True)
def warn_spy(mocker):
    return mocker.patch(V + "get_talk_warnings", return_value=[])


def _break(ev, room=None, start=None, end=None, description="Coffee"):
    slot = _FakeTalkSlot(
        pk=ev.next_pk(),
        schedule=ev.wip_schedule,
        submission=None,
        room=room,
        start=start,
        end=end,
        description=description,
        slot_type="break",
    )
    ev.wip_schedule._talks.append(slot)
    return slot


def _talk(ev, room=None, start=None, end=None, title="Talk", **sub_kwargs):
    sub = SimpleNamespace(
        pk=ev.next_pk(),
        title=title,
        sorted_speakers=[],
        submission_type=SimpleNamespace(name="Talk", default_duration=30),
        track=None,
        state="confirmed",
        description="",
        abstract="",
        notes="",
        duration=30,
        content_locale="en",
        do_not_record=False,
        orga_urls=SimpleNamespace(base="/orga/sub/1/"),
        get_duration=lambda: 30,
        **sub_kwargs,
    )
    slot = _FakeTalkSlot(
        pk=ev.next_pk(),
        schedule=ev.wip_schedule,
        submission=sub,
        room=room,
        start=start,
        end=end,
    )
    ev.wip_schedule._talks.append(slot)
    return slot, sub


def _patch(ev, user, pk, body):
    request = _rf.patch("/", data=json.dumps(body), content_type="application/json")
    request.event = ev
    request.user = user
    view = TalkUpdate()
    view.request = request
    view.kwargs = {"event": ev.slug, "pk": pk}
    resp = view.patch(request, event=ev.slug, pk=pk)
    return resp, json.loads(resp.content)


def _availabilities(ev, on):
    ev.cfp.request_availabilities = on


def test_V2_089_BB_01(ev, user, room, task, warn_spy):
    _availabilities(ev, True)
    slot, sub = _talk(ev, room, at(9), at(9, 30), title="ABC")
    r3 = _add_room(ev)
    resp, data = _patch(
        ev,
        user,
        slot.pk,
        {"start": "2026-12-10T11:00:00+01:00", "room": r3.pk, "title": "X"},
    )
    assert slot.room_id == r3.pk and slot.start == at(10)
    assert data["title"] == "ABC" and data["room"] == r3.pk and isinstance(data["warnings"], list)
    assert warn_spy.call_args.kwargs["with_speakers"] is True
    assert resp.status_code == 200 and task.apply_async.called


def test_V2_089_BB_02(ev, user, room, task, warn_spy):
    _availabilities(ev, False)
    brk = _break(ev, room, at(9), at(9, 30))
    resp, data = _patch(
        ev,
        user,
        brk.pk,
        {"start": "2026-12-10T15:00:00+01:00", "duration": "45", "title": "Lunch"},
    )
    assert brk.room_id == room.pk and brk.start == at(14) and brk.end == at(14, 45)
    assert str(brk.description) == "Lunch" and data["title"] == "Lunch"
    assert warn_spy.call_args.kwargs["with_speakers"] is False and resp.status_code == 200


def test_V2_089_BB_03(ev, user, room, task):
    brk = _break(ev, room, at(9), at(9, 30))
    body = {"start": "2026-12-10T15:00:00+01:00", "end": "2026-12-10T16:00:00+01:00", "title": ""}
    resp, data = _patch(ev, user, brk.pk, body)
    assert (brk.start, brk.end) == (at(14), at(15)) and str(brk.description) == "Coffee"
    assert resp.status_code == 200 and data["title"] == "Coffee"


def test_V2_089_BB_04(ev, user, room, task):
    slot, _ = _talk(ev, room, at(9), at(9, 30))
    resp, data = _patch(ev, user, slot.pk, {})
    assert slot.start is None and slot.room_id is None
    assert resp.status_code == 200 and data["start"] is None and task.apply_async.called


# NGHI LỖI: không kiểm tra talk None -> AttributeError
def test_V2_089_BB_05(ev, user, room, task):
    _talk(ev, room, at(9), at(9, 30))
    with pytest.raises(Http404):
        _patch(ev, user, 99999, {"start": "2026-12-10T12:00:00+01:00"})


@pytest.mark.parametrize(
    "body",
    [{"start": "abc"}, {"start": "2026-12-10T12:00:00+01:00", "duration": "x"}],
    ids=["V2-089-BB-06", "V2-089-BB-09"],
)
# NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400
def test_talkupdate_bad_input(ev, user, room, task, body):
    slot, _ = _talk(ev, room, at(9), at(9, 30))
    resp, _ = _patch(ev, user, slot.pk, body)
    assert resp.status_code == 400


@pytest.mark.parametrize("hidden", [False, True], ids=["V2-089-BB-07", "V2-089-BB-08"])
def test_talkupdate_room_unavailable(ev, user, room, task, hidden):
    slot, _ = _talk(ev, None if not hidden else room, at(9), at(9, 30))
    body = {"start": "2026-12-10T12:00:00+01:00"}
    if hidden:
        body["room"] = _add_room(ev, hidden=True).pk
    resp, data = _patch(ev, user, slot.pk, body)
    assert resp.status_code == 400 and data == {"error": "Room unavailable."}
    assert slot.start == at(9)
```
