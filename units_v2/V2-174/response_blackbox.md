# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-174` (`SpeakerTable.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_174_SpeakerTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Has_arrived_permission | P1: None → gọi self.has_event_permission('mark_arrived'); P2: True → gán trực tiếp, không gọi has_event_permission; P3: False → gán trực tiếp False, không gọi has_event_permission | không có |
| Self.has_update_permission | P1: True → giữ nguyên list(self.exclude); P2: False → cộng thêm list(self.sensitive_columns) vào self.exclude | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-174-BB-01` | Phân hoạch | has_arrived_permission: P1; has_update_permission: P1 | exclude=('a',), sensitive_columns=('email',), has_event_permission('mark_arrived') -> True | SpeakerTable(has_arrived_permission=None) | self.has_arrived_permission is True, self.exclude == ['a'], đã gọi has_event_permission('mark_arrived') | Đúng như kết quả mong đợi | **Pass** |
| `V2-174-BB-02` | Phân hoạch | has_arrived_permission: P2; has_update_permission: P2 | exclude=('a',), sensitive_columns=('email', 'phone'), has_update_permission=False | SpeakerTable(has_arrived_permission=True) | self.has_arrived_permission is True, không gọi has_event_permission, self.exclude == ['a', 'email', 'phone'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-174-BB-03` | Phân hoạch | has_arrived_permission: P3; has_update_permission: P1 | exclude=(), sensitive_columns=('email',), has_update_permission=True | SpeakerTable(has_arrived_permission=False) | self.has_arrived_permission is False, không gọi has_event_permission, self.exclude == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-174-BB-04` | Phân hoạch | has_arrived_permission: P1; has_update_permission: P2 | exclude=['x'], sensitive_columns=('email',), has_event_permission('mark_arrived') -> False, has_update_permission=False | SpeakerTable() | self.has_arrived_permission is False, đã gọi has_event_permission('mark_arrived'), self.exclude == ['x', 'email'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_174_SpeakerTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_174_SpeakerTable___init.py
"""V2-174 (SpeakerTable.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): has_arrived_permission, self.has_update_permission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.orga.tables.speaker import SpeakerTable

pytestmark = pytest.mark.unit

def _setup_super(monkeypatch, *, exclude, sensitive, has_update, perm_return):
    perm_calls = []

    def fake_super_init(self, *args, **kwargs):
        self.exclude = exclude
        self.sensitive_columns = sensitive
        self.has_update_permission = has_update
        self.has_event_permission = lambda name: perm_calls.append(name) or perm_return

    monkeypatch.setattr(SpeakerTable.__mro__[1], "__init__", fake_super_init, raising=False)
    return perm_calls

def test_V2_174_BB_01(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch, exclude=("a",), sensitive=("email",), has_update=True, perm_return=True
    )
    table = SpeakerTable(has_arrived_permission=None)
    assert table.has_arrived_permission is True
    assert table.exclude == ["a"]
    assert perm_calls == ["mark_arrived"]

def test_V2_174_BB_02(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch,
        exclude=("a",),
        sensitive=("email", "phone"),
        has_update=False,
        perm_return=False,
    )
    table = SpeakerTable(has_arrived_permission=True)
    assert table.has_arrived_permission is True
    assert perm_calls == []
    assert table.exclude == ["a", "email", "phone"]

def test_V2_174_BB_03(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch, exclude=(), sensitive=("email",), has_update=True, perm_return=True
    )
    table = SpeakerTable(has_arrived_permission=False)
    assert table.has_arrived_permission is False
    assert perm_calls == []
    assert table.exclude == []

def test_V2_174_BB_04(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch, exclude=["x"], sensitive=("email",), has_update=False, perm_return=False
    )
    table = SpeakerTable()
    assert table.has_arrived_permission is False
    assert perm_calls == ["mark_arrived"]
    assert table.exclude == ["x", "email"]
```
