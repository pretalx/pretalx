# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-191` (`TalkSlot.id_suffix`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/models/slot.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_191_TalkSlot_id_suffix.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số khung giờ của bài nộp trong lịch (all_slots) | Số lượng phần tử (bước nhảy 1) | 3 khung giờ | 0 (1 - 1, không thể < 0, ném ValueError), 1 (ngưỡng trả về rỗng), 2 (1 + 1, trả về chỉ số) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ trình bày nhiều lần (`self.event.get_feature_flag("present_multiple_times")`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cờ trình bày nhiều lần (self.event.get_feature_flag("present_multiple_times")) | P1: Tắt (False → trả về chuỗi rỗng); P2: Bật (True → kiểm tra danh sách khung giờ) | — |
| Số khung giờ của bài nộp trong lịch (all_slots) | P1: Đúng 1 khung giờ chứa bản thân (trả về chuỗi rỗng); P2: Từ 2 khung giờ trở lên chứa bản thân ở vị trí i (trả về f"-{i}") | P3: Rỗng (0 khung giờ) hoặc không chứa bản thân (ném ValueError) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-191-BB-01` | Phân hoạch | present_multiple_times: P1 | event.get_feature_flag("present_multiple_times") == False | TalkSlot.id_suffix.func(slot) | "" và không truy vấn TalkSlot.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-02` | Phân hoạch | present_multiple_times: P2; all_slots: P1 | Cờ True; all_slots = [slot] | TalkSlot.id_suffix.func(slot) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-03` | Phân hoạch | present_multiple_times: P2; all_slots: P2 (self ở vị trí 0) | Cờ True; all_slots = [slot, other1, other2] | TalkSlot.id_suffix.func(slot) | "-0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-04` | Phân hoạch | present_multiple_times: P2; all_slots: P2 (self ở vị trí 2) | Cờ True; all_slots = [other1, other2, slot] | TalkSlot.id_suffix.func(slot) | "-2" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-05` | Phân hoạch | present_multiple_times: P2; all_slots: P3 | Cờ True; all_slots = [] | TalkSlot.id_suffix.func(slot) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-06` | Cận biên | len(all_slots) == 0 (1 - 1, P3) | Cờ present_multiple_times bật; all_slots = [] | TalkSlot.id_suffix.func(slot) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-07` | Biên | len(all_slots) == 1 (ngưỡng == 1, P1) | Cờ present_multiple_times bật; all_slots = [slot] | TalkSlot.id_suffix.func(slot) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-08` | Cận biên | len(all_slots) == 2 (1 + 1, P2, vị trí đầu) | Cờ present_multiple_times bật; all_slots = [slot, other] | TalkSlot.id_suffix.func(slot) | "-0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-191-BB-09` | Cận biên | len(all_slots) == 2 (1 + 1, P2, vị trí cuối) | Cờ present_multiple_times bật; all_slots = [other, slot] | TalkSlot.id_suffix.func(slot) | "-1" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_191_TalkSlot_id_suffix.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_191_TalkSlot_id_suffix.py
"""V2-191 (TalkSlot.id_suffix) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): all_slots (danh sách TalkSlot cùng submission_id và schedule_id)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event.get_feature_flag("present_multiple_times")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.schedule.models.slot import TalkSlot

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_slot(*, flag_enabled, submission_id=10, schedule_id=20):
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=flag_enabled))
    return SimpleNamespace(
        event=event, submission_id=submission_id, schedule_id=schedule_id
    )

def _patch_slots(monkeypatch, slots):
    qs = MagicMock()
    qs.order_by.return_value = slots
    filter_mock = MagicMock(return_value=qs)
    monkeypatch.setattr(TalkSlot.objects, "filter", filter_mock)
    return filter_mock, qs

def test_V2_191_BB_01_feature_flag_disabled_returns_empty(monkeypatch):
    slot = _make_slot(flag_enabled=False)
    filter_mock, _ = _patch_slots(monkeypatch, [slot])

    assert TalkSlot.id_suffix.func(slot) == ""
    filter_mock.assert_not_called()

def test_V2_191_BB_02_single_slot_returns_empty(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    filter_mock, qs = _patch_slots(monkeypatch, [slot])

    assert TalkSlot.id_suffix.func(slot) == ""
    filter_mock.assert_called_once_with(submission_id=10, schedule_id=20)
    qs.order_by.assert_called_once_with("start")

def test_V2_191_BB_03_multiple_slots_first_index(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    _patch_slots(monkeypatch, [slot, object(), object()])

    assert TalkSlot.id_suffix.func(slot) == "-0"

def test_V2_191_BB_04_multiple_slots_last_index(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    _patch_slots(monkeypatch, [object(), object(), slot])

    assert TalkSlot.id_suffix.func(slot) == "-2"

def test_V2_191_BB_05_empty_slots_raises_value_error(monkeypatch):
    slot = _make_slot(flag_enabled=True)
    _patch_slots(monkeypatch, [])

    with pytest.raises(ValueError):
        TalkSlot.id_suffix.func(slot)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup(monkeypatch, slots):
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        submission_id=1,
        schedule_id=2,
    )
    resolved = [slot if item == "SELF" else item for item in slots]
    qs = MagicMock()
    qs.order_by.return_value = resolved
    monkeypatch.setattr(TalkSlot.objects, "filter", lambda **kwargs: qs)
    return slot

def test_V2_191_BB_06_len_zero_raises_value_error(monkeypatch):
    slot = _setup(monkeypatch, [])
    with pytest.raises(ValueError):
        TalkSlot.id_suffix.func(slot)

def test_V2_191_BB_07_len_one_boundary_returns_empty(monkeypatch):
    slot = _setup(monkeypatch, ["SELF"])
    assert TalkSlot.id_suffix.func(slot) == ""

def test_V2_191_BB_08_len_two_first_position(monkeypatch):
    slot = _setup(monkeypatch, ["SELF", object()])
    assert TalkSlot.id_suffix.func(slot) == "-0"

def test_V2_191_BB_09_len_two_second_position(monkeypatch):
    slot = _setup(monkeypatch, [object(), "SELF"])
    assert TalkSlot.id_suffix.func(slot) == "-1"
```
