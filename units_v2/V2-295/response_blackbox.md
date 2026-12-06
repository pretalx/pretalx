# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-295` (`Team.events`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/models/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_295_Team_events.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.all_events | P1: True → trả về self.organiser.events.all(); P2: False → trả về self.limit_events.all() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-295-BB-01` | Phân hoạch | self.all_events: P1 | team.all_events = True; team.organiser.events.all() trả về org_qs; team.limit_events.all() trả về lim_qs | Team.events.func(team) | Trả về org_qs; organiser.events.all() được gọi 1 lần; limit_events.all() không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-295-BB-02` | Phân hoạch | self.all_events: P2 | team.all_events = False; team.organiser.events.all() trả về org_qs; team.limit_events.all() trả về lim_qs | Team.events.func(team) | Trả về lim_qs; limit_events.all() được gọi 1 lần; organiser.events.all() không được gọi | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_295_Team_events.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_295_Team_events.py
"""V2-295 (Team.events) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.all_events
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.event.models.organiser import Team

def test_V2_295_BB_01_all_events_true():
    """V2-295-BB-01: all_events=True -> trả về organiser.events.all()."""
    org_qs = ["ev1", "ev2"]
    org_events = MagicMock()
    org_events.all.return_value = org_qs
    limit_events = MagicMock()
    limit_events.all.return_value = ["ev1"]

    team = SimpleNamespace(
        all_events=True,
        organiser=SimpleNamespace(events=org_events),
        limit_events=limit_events,
    )

    result = Team.events.func(team)

    assert result == org_qs
    org_events.all.assert_called_once_with()
    limit_events.all.assert_not_called()

def test_V2_295_BB_02_all_events_false():
    """V2-295-BB-02: all_events=False -> trả về limit_events.all()."""
    lim_qs = ["ev1"]
    org_events = MagicMock()
    org_events.all.return_value = ["ev1", "ev2"]
    limit_events = MagicMock()
    limit_events.all.return_value = lim_qs

    team = SimpleNamespace(
        all_events=False,
        organiser=SimpleNamespace(events=org_events),
        limit_events=limit_events,
    )

    result = Team.events.func(team)

    assert result == lim_qs
    limit_events.all.assert_called_once_with()
    org_events.all.assert_not_called()
```
