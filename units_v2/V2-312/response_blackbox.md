# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-312` (`TrackTable.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_312_TrackTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.get_feature_flag('attendee_signup') | P1: True -> không thêm exclude; P2: False -> thêm 'attendee_signup_required' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-312-BB-01` | Phân hoạch | event.get_feature_flag('attendee_signup'): P1 | event feature_flags attendee_signup=True; trước đó đã tạo 1 TrackTable với flag False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' không có trong table.exclude (Meta.exclude của lớp không bị mutate); table.exclude là list | Đúng như kết quả mong đợi | **Pass** |
| `V2-312-BB-02` | Phân hoạch | event.get_feature_flag('attendee_signup'): P2 | attendee_signup=False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' có trong table.exclude | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_312_TrackTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_312_TrackTable___init.py
"""V2-312 (TrackTable.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.get_feature_flag('attendee_signup')
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.tables.cfp import TrackTable


class _DummyEvent:
    def __init__(self):
        self.feature_flags = {}
        self.cfp = SimpleNamespace(urls=SimpleNamespace(tracks="/orga/cfp/tracks/"))

    def get_feature_flag(self, flag):
        return bool(self.feature_flags.get(flag, False))


@pytest.fixture
def event():
    return _DummyEvent()


@pytest.fixture
def orga_user():
    return SimpleNamespace(pk=1, has_perm=lambda perm, obj=None: True)


def test_V2_312_BB_01(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    TrackTable([], event=event, user=orga_user)
    event.feature_flags["attendee_signup"] = True
    table = TrackTable([], event=event, user=orga_user)
    assert isinstance(table.exclude, list)
    assert "attendee_signup_required" not in table.exclude
    assert "attendee_signup_required" not in (TrackTable._meta.exclude or ())


def test_V2_312_BB_02(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    table = TrackTable([], event=event, user=orga_user)
    assert "attendee_signup_required" in table.exclude
```
