# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-375` (`Room.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/models/room.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_375_Room_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.hidden | P1: False → hợp lệ; P2: True (chỉ hợp lệ khi pk=None hoặc is_in_use=False) | P3: hidden=True kết hợp pk truthy và is_in_use=True → ValidationError |
| Self.pk | P1: None (phòng mới); P2: giá trị khóa chính truthy (VD: 1) | — |
| Self.is_in_use | P1: False (chưa dùng trong lịch); P2: True (đang dùng trong lịch) | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-375-BB-01` | Phân hoạch | hidden: P3 (True); pk: P2 (1); is_in_use: P2 (True) | super().clean được stub | hidden=True, pk=1, is_in_use=True | Ném ValidationError chứa lỗi trường "hidden" bằng ROOM_IN_USE_ERROR | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-02` | Phân hoạch | hidden: P1 (False); pk: P2 (1); is_in_use: P2 (True) | super().clean được stub | hidden=False, pk=1, is_in_use=True | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-03` | Phân hoạch | hidden: P2 (True); pk: P1 (None); is_in_use: P2 (True) | super().clean được stub | hidden=True, pk=None, is_in_use=True | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-375-BB-04` | Phân hoạch | hidden: P2 (True); pk: P2 (1); is_in_use: P1 (False) | super().clean được stub | hidden=True, pk=1, is_in_use=False | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_375_Room_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_375_Room_clean.py
"""V2-375 (Room.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.hidden, self.pk, self.is_in_use
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import ValidationError

from django.db import models

from pretalx.schedule.models.room import ROOM_IN_USE_ERROR, Room

def _make_room(monkeypatch, hidden, pk, is_in_use):
    super_clean = MagicMock()
    monkeypatch.setattr(models.Model, "clean", super_clean)
    monkeypatch.setattr(Room, "is_in_use", property(lambda self: is_in_use))
    room = object.__new__(Room)
    room.hidden = hidden
    room.id = pk
    return room, super_clean

def test_V2_375_BB_01_hidden_existing_in_use_raises_validation_error(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=1, is_in_use=True)

    with pytest.raises(ValidationError) as exc_info:
        room.clean()

    super_clean.assert_called_once_with()
    assert exc_info.value.message_dict == {"hidden": [str(ROOM_IN_USE_ERROR)]}

def test_V2_375_BB_02_not_hidden_passes(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=False, pk=1, is_in_use=True)

    assert room.clean() is None
    super_clean.assert_called_once_with()

def test_V2_375_BB_03_hidden_without_pk_passes(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=None, is_in_use=True)

    assert room.clean() is None
    super_clean.assert_called_once_with()

def test_V2_375_BB_04_hidden_not_in_use_passes(monkeypatch):
    room, super_clean = _make_room(monkeypatch, hidden=True, pk=1, is_in_use=False)

    assert room.clean() is None
    super_clean.assert_called_once_with()
```
