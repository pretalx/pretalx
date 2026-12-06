# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-092` (`merged_speaker_availabilities`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/domain/availability.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_092_merged_speaker_availabilities.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số diễn giả có lịch rảnh của bài nói | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | `0` (cận biên `1-1`, không thể < 0), `1` (biên `== 1`), `2` (cận biên `1+1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bài nộp gắn với slot (`talk.submission`), Người gắn với lịch rảnh (`availability.person`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bài nộp gắn với slot (`talk.submission`) | P1: có bài nộp; P2: None (slot nghỉ – bị loại khỏi danh sách xét) | — |
| Số diễn giả có lịch rảnh của bài nói | P1: 0 → []; P2: 1 → hợp (union); P3: >= 2 → giao (intersection) | — |
| Người gắn với lịch rảnh (`availability.person`) | P1: có diễn giả; P2: None (lịch phòng/sự kiện – bị bỏ qua) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-092-BB-01` | Phân hoạch | submission: P1; số diễn giả có lịch rảnh: P2; person: P2 | Talk T1 có speaker A, B; A có avail 10-12, B không có; room có availability (person=None) 08-20 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-12:00]; room avail bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-02` | Phân hoạch | submission: P1; số diễn giả có lịch rảnh: P3; person: P1 | Talk T1 có speaker A: 10-11; B: 12-13 (rời nhau) | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-03` | Phân hoạch | submission: P2 | Schedule có slot break không submission và talk T1 | merged_speaker_availabilities(schedule) | Slot break không có trong result | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-04` | Cận biên | số diễn giả có lịch rảnh: 0 (cận biên 1-1; không thể < 0) | Talk T1 có speaker không availability | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-05` | Biên | số diễn giả có lịch rảnh: 1 (biên == 1) | Speaker A có avail 10:00-12:00 và 11:00-13:00 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-13:00] (union) | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-06` | Cận biên | số diễn giả có lịch rảnh: 2 (cận biên 1+1; giao nhau) | A: 10-14; B: 12-16 | merged_speaker_availabilities(schedule) (talk có A,B) | result[T1.id] == [Availability 12:00-14:00] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_092_merged_speaker_availabilities.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_092_merged_speaker_availabilities.py
"""V2-092 (merged_speaker_availabilities) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số speaker có availability (speaker_sets)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): talk.submission, availability.person
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace

from pretalx.schedule.domain.availability import merged_speaker_availabilities
from pretalx.schedule.models import Availability

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def _dt(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=dt.timezone.utc)


class _AvailQuery:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, **kwargs):
        items = self._items
        if kwargs.get("person__isnull") is False:
            items = [a for a in items if a.person_id is not None]
        return _AvailQuery(items)

    def __iter__(self):
        return iter(self._items)


class _TalkQuery:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, **kwargs):
        items = self._items
        if kwargs.get("submission__isnull") is False:
            items = [t for t in items if t.submission is not None]
        return _TalkQuery(items)

    def select_related(self, *fields):
        return self

    def with_sorted_speakers(self):
        return self

    def __iter__(self):
        return iter(self._items)


def _schedule(*, avails=(), talks=()):
    return SimpleNamespace(
        event=SimpleNamespace(valid_availabilities=_AvailQuery(avails)),
        talks=_TalkQuery(talks),
    )


def _talk(pk, speakers=()):
    return SimpleNamespace(
        id=pk,
        submission=SimpleNamespace(sorted_speakers=list(speakers)),
    )


def test_V2_092_BB_01():
    sp_a = SimpleNamespace(pk=1)
    sp_b = SimpleNamespace(pk=2)
    slot = _talk(10, [sp_a, sp_b])
    avails = [
        Availability(person_id=sp_a.pk, start=_dt(10), end=_dt(12)),
        Availability(room_id=99, start=_dt(8), end=_dt(20)),
    ]
    res = merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))
    assert [(a.start, a.end) for a in res[slot.id]] == [(_dt(10), _dt(12))]


def test_V2_092_BB_02():
    sp_a = SimpleNamespace(pk=1)
    sp_b = SimpleNamespace(pk=2)
    slot = _talk(10, [sp_a, sp_b])
    avails = [
        Availability(person_id=sp_a.pk, start=_dt(10), end=_dt(11)),
        Availability(person_id=sp_b.pk, start=_dt(12), end=_dt(13)),
    ]
    assert merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))[slot.id] == []


def test_V2_092_BB_03():
    slot = _talk(10, [])
    brk = SimpleNamespace(id=11, submission=None)
    res = merged_speaker_availabilities(_schedule(talks=[slot, brk]))
    assert slot.id in res
    assert brk.id not in res


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_092_BB_04():
    sp = SimpleNamespace(pk=1)
    slot = _talk(10, [sp])
    assert merged_speaker_availabilities(_schedule(talks=[slot]))[slot.id] == []


def test_V2_092_BB_05():
    sp = SimpleNamespace(pk=1)
    slot = _talk(10, [sp])
    avails = [
        Availability(person_id=sp.pk, start=_dt(10), end=_dt(12)),
        Availability(person_id=sp.pk, start=_dt(11), end=_dt(13)),
    ]
    res = merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))[slot.id]
    assert [(a.start, a.end) for a in res] == [(_dt(10), _dt(13))]


def test_V2_092_BB_06():
    sp_a = SimpleNamespace(pk=1)
    sp_b = SimpleNamespace(pk=2)
    slot = _talk(10, [sp_a, sp_b])
    avails = [
        Availability(person_id=sp_a.pk, start=_dt(10), end=_dt(14)),
        Availability(person_id=sp_b.pk, start=_dt(12), end=_dt(16)),
    ]
    res = merged_speaker_availabilities(_schedule(avails=avails, talks=[slot]))[slot.id]
    assert [(a.start, a.end) for a in res] == [(_dt(12), _dt(14))]
```
