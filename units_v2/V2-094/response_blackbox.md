# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-094` (`ScheduleData.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/interfaces/exporters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_094_ScheduleData___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| With_tags | P1: None (không gán lên instance); P2: khác None (True hoặc False | gán self.with_tags) |
| With_accepted | P1: None (không gán lên instance); P2: khác None (True hoặc False | gán self.with_accepted) |
| With_breaks | P1: None (không gán lên instance); P2: khác None (True hoặc False | gán self.with_breaks) |
| Talks_filter | P1: None (không gán lên instance); P2: khác None (vd. {"track": 1} hoặc {}, gán self.talks_filter) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-094-BB-01` | Phân hoạch | with_tags: P1; with_accepted: P1; with_breaks: P1; talks_filter: P1 | Stub BaseExporter.__init__ | ScheduleData(schedule) | Gọi super().__init__(schedule), không ghi đè bất kỳ thuộc tính nào vào instance.__dict__ | Đúng như kết quả mong đợi | **Pass** |
| `V2-094-BB-02` | Phân hoạch | with_tags: P2 (True); with_accepted: P2 (True); with_breaks: P2 (True); talks_filter: P2 ({"track": 1}) | Stub BaseExporter.__init__ | ScheduleData(schedule, with_accepted=True, with_breaks=True, talks_filter={"track": 1}, with_tags=True) | Gọi super().__init__(schedule), cả 4 thuộc tính đều được gán đúng giá trị trên instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-094-BB-03` | Phân hoạch | with_tags: P2 (False); with_accepted: P2 (False); with_breaks: P2 (False); talks_filter: P2 ({}) | Giá trị falsy nhưng khác None | ScheduleData(schedule, with_accepted=False, with_breaks=False, talks_filter={}, with_tags=False) | Cả 4 thuộc tính vẫn được gán (False, False, {}, False) do kiểm tra is not None | Đúng như kết quả mong đợi | **Pass** |
| `V2-094-BB-04` | Phân hoạch | Hỗn hợp: with_tags: P2 (True), with_accepted: P1 (None), with_breaks: P2 (False), talks_filter: P1 (None) | Stub BaseExporter.__init__ | ScheduleData(schedule, with_breaks=False, with_tags=True) | Chỉ gán with_tags=True và with_breaks=False vào instance.__dict__; không ghi đè with_accepted, talks_filter | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_094_ScheduleData___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_094_ScheduleData___init.py
"""V2-094 (ScheduleData.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): with_tags, with_accepted, with_breaks, talks_filter
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.exporter import BaseExporter

from pretalx.schedule.interfaces.exporters import ScheduleData

pytestmark = pytest.mark.unit

@pytest.fixture
def super_calls(monkeypatch):
    calls = []

    def fake_base_init(self, event, *args, **kwargs):
        calls.append((self, event))

    monkeypatch.setattr(BaseExporter, "__init__", fake_base_init)
    return calls

def test_V2_094_BB_01_all_optional_params_none(super_calls):
    schedule = SimpleNamespace(pk=1)
    obj = ScheduleData(schedule)

    assert super_calls == [(obj, schedule)]
    assert "with_tags" not in obj.__dict__
    assert "with_accepted" not in obj.__dict__
    assert "with_breaks" not in obj.__dict__
    assert "talks_filter" not in obj.__dict__

def test_V2_094_BB_02_all_optional_params_truthy(super_calls):
    schedule = SimpleNamespace(pk=2)
    obj = ScheduleData(
        schedule,
        with_accepted=True,
        with_breaks=True,
        talks_filter={"track": 1},
        with_tags=True,
    )

    assert super_calls == [(obj, schedule)]
    assert obj.with_tags is True
    assert obj.with_accepted is True
    assert obj.with_breaks is True
    assert obj.talks_filter == {"track": 1}

def test_V2_094_BB_03_all_optional_params_falsy_but_not_none(super_calls):
    schedule = SimpleNamespace(pk=3)
    obj = ScheduleData(
        schedule,
        with_accepted=False,
        with_breaks=False,
        talks_filter={},
        with_tags=False,
    )

    assert super_calls == [(obj, schedule)]
    assert obj.__dict__["with_tags"] is False
    assert obj.__dict__["with_accepted"] is False
    assert obj.__dict__["with_breaks"] is False
    assert obj.__dict__["talks_filter"] == {}

def test_V2_094_BB_04_mixed_none_and_non_none(super_calls):
    schedule = SimpleNamespace(pk=4)
    obj = ScheduleData(schedule, with_breaks=False, with_tags=True)

    assert super_calls == [(obj, schedule)]
    assert obj.__dict__["with_tags"] is True
    assert obj.__dict__["with_breaks"] is False
    assert "with_accepted" not in obj.__dict__
    assert "talks_filter" not in obj.__dict__
```
