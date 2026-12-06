# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-125` (`copy_slot`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/domain/slot.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_125_copy_slot.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách trường của slot (slot._meta.fields) | Số lượng phần tử (bước nhảy 1) | 4 trường | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lịch trình đích (schedule), Cờ lưu cơ sở dữ liệu (save).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách trường của slot (slot._meta.fields) | P1: rỗng []; P2: chỉ gồm 'id' hoặc 'schedule' (bị bỏ qua); P3: gồm trường thường (như room_id, start) kèm hoặc không kèm 'id' và 'schedule' | — |
| Lịch trình đích (schedule) | P1: đối tượng lịch đích bất kỳ (gán vào new_slot.schedule) | — |
| Cờ lưu cơ sở dữ liệu (save) | P1: True (gọi new_slot.save()); P2: False (không gọi new_slot.save()) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-125-BB-01` | Phân hoạch | fields: P1; schedule: P1; save: P1 | TalkSlot stub, fields=[] | copy_slot(slot, schedule=target_sched) | new_slot.schedule is target_sched, gọi save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-02` | Phân hoạch | fields: P2; schedule: P1; save: P2 | fields=[id, schedule], slot.id=10, slot.schedule='old' | copy_slot(slot, schedule=target_sched, save=False) | Không sao chép id và schedule từ slot, new_slot.schedule is target_sched, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-03` | Phân hoạch | fields: P3; schedule: P1; save: P1 | fields=[id, schedule, room, start] | copy_slot(slot, schedule=target_sched, save=True) | Sao chép room_id, start, bỏ qua id và schedule, gọi save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-04` | Phân hoạch | fields: P3; schedule: P1; save: P2 | fields=[room, end] | copy_slot(slot, schedule=target_sched, save=False) | Sao chép room_id, end, giữ schedule=target_sched, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-05` | Biên | số phần tử slot._meta.fields: 0 (min, vòng lặp 0 lần) | fields=[] | copy_slot(slot, schedule=target, save=False) | new_slot.schedule is target, không sao chép thêm thuộc tính nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-06` | Cận biên | số phần tử slot._meta.fields: 1 (min+1, vòng lặp 1 lần) | fields=[room] | copy_slot(slot, schedule=target, save=False) | Sao chép đúng 1 thuộc tính room_id | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-07` | Cận biên | số phần tử slot._meta.fields: 2 (vòng lặp 2 lần: 1 bỏ qua + 1 sao chép) | fields=[id, room] | copy_slot(slot, schedule=target, save=False) | Bỏ qua id, sao chép room_id | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_125_copy_slot.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_125_copy_slot.py
"""V2-125 (copy_slot) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): slot._meta.fields
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): schedule, save
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import slot as slot_module
from pretalx.schedule.domain.slot import copy_slot

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _FakeTalkSlot:
    def __init__(self, schedule=None):
        self.schedule = schedule
        self.saved = 0

    def save(self):
        self.saved += 1

def _field(name, attname=None):
    return SimpleNamespace(name=name, attname=attname or name)

def test_V2_125_BB_01(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(_meta=SimpleNamespace(fields=[]))
    new_slot = copy_slot(src, schedule=target)
    assert new_slot.schedule is target
    assert new_slot.saved == 1

def test_V2_125_BB_02(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        id=10,
        schedule="old",
        _meta=SimpleNamespace(fields=[_field("id"), _field("schedule")]),
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert not hasattr(new_slot, "id")
    assert new_slot.schedule is target
    assert new_slot.saved == 0

def test_V2_125_BB_03(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        id=10,
        schedule="old",
        room_id=3,
        start="2026-05-01T10:00",
        _meta=SimpleNamespace(
            fields=[
                _field("id"),
                _field("schedule"),
                _field("room", "room_id"),
                _field("start"),
            ]
        ),
    )
    new_slot = copy_slot(src, schedule=target, save=True)
    assert not hasattr(new_slot, "id")
    assert new_slot.schedule is target
    assert new_slot.room_id == 3
    assert new_slot.start == "2026-05-01T10:00"
    assert new_slot.saved == 1

def test_V2_125_BB_04(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        room_id=5,
        end="2026-05-01T11:00",
        _meta=SimpleNamespace(
            fields=[_field("room", "room_id"), _field("end")]
        ),
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.room_id == 5
    assert new_slot.end == "2026-05-01T11:00"
    assert new_slot.schedule is target
    assert new_slot.saved == 0

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_125_BB_05(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(_meta=SimpleNamespace(fields=[]))
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.schedule is target
    assert new_slot.saved == 0

def test_V2_125_BB_06(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        room_id=7, _meta=SimpleNamespace(fields=[_field("room", "room_id")])
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert new_slot.room_id == 7

def test_V2_125_BB_07(monkeypatch):
    monkeypatch.setattr(slot_module, "TalkSlot", _FakeTalkSlot)
    target = SimpleNamespace(name="target")
    src = SimpleNamespace(
        id=99,
        room_id=8,
        _meta=SimpleNamespace(fields=[_field("id"), _field("room", "room_id")]),
    )
    new_slot = copy_slot(src, schedule=target, save=False)
    assert not hasattr(new_slot, "id")
    assert new_slot.room_id == 8
```
