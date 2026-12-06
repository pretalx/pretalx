# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-286` (`activate_event`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_286_activate_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event (trạng thái qua activation_blockers) | P1: không có điều kiện chặn (exceptions=[]) → kích hoạt, lưu, ghi log, trả về ([], extra_messages); P2: có điều kiện chặn (exceptions không rỗng) → từ chối kích hoạt, trả về (exceptions, []) | không có |
| Request | P1: None (mặc định); P2: đối tượng request cụ thể (truyền tiếp vào activation_blockers) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-286-BB-01` | Phân hoạch | event: P2 (bị chặn); request: P1 | activation_blockers trả về (['err1'], ['ignored']), event.is_public = False | activate_event(event, user=user) | Trả về (['err1'], []); event.is_public vẫn là False; không gọi save(), log_action() | Đúng như kết quả mong đợi | **Pass** |
| `V2-286-BB-02` | Phân hoạch | event: P1 (hợp lệ | có extra_messages); request: P1 | activation_blockers trả về ([], ['plugin ok']), event.is_public = False | activate_event(event, user=user) | Trả về ([], ['plugin ok']); event.is_public is True; gọi save() và log_action('pretalx.event.activate', person=user, orga=True, data={}) | **Đúng như kết quả mong đợi** |
| `V2-286-BB-03` | Phân hoạch | event: P1 (hợp lệ); request: P2 | activation_blockers trả về ([], []), event.is_public = False | activate_event(event, user=user, request=req) | activation_blockers được gọi với request=req, check=False; trả về ([], []); event.is_public is True | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_286_activate_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_286_activate_event.py
"""V2-286 (activate_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event (trạng thái qua activation_blockers), request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.event.domain.event as event_domain

from pretalx.event.domain.event import activate_event

def _make_event():
    return SimpleNamespace(
        is_public=False,
        save=MagicMock(),
        log_action=MagicMock(),
    )

def test_V2_286_BB_01_vetoed_by_blockers_returns_exceptions(monkeypatch):
    blockers = MagicMock(return_value=(["err1"], ["ignored"]))
    monkeypatch.setattr(event_domain, "activation_blockers", blockers)
    event = _make_event()
    user = SimpleNamespace(email="orga@example.com")

    exceptions, extra = activate_event(event, user=user)

    assert exceptions == ["err1"]
    assert extra == []
    assert event.is_public is False
    event.save.assert_not_called()
    event.log_action.assert_not_called()

def test_V2_286_BB_02_succeeds_and_returns_extra_messages(monkeypatch):
    blockers = MagicMock(return_value=([], ["plugin ok"]))
    monkeypatch.setattr(event_domain, "activation_blockers", blockers)
    event = _make_event()
    user = SimpleNamespace(email="orga@example.com")

    exceptions, extra = activate_event(event, user=user)

    assert exceptions == []
    assert extra == ["plugin ok"]
    assert event.is_public is True
    event.save.assert_called_once_with()
    event.log_action.assert_called_once_with(
        "pretalx.event.activate", person=user, orga=True, data={}
    )

def test_V2_286_BB_03_forwards_request_to_activation_blockers(monkeypatch):
    blockers = MagicMock(return_value=([], []))
    monkeypatch.setattr(event_domain, "activation_blockers", blockers)
    event = _make_event()
    user = SimpleNamespace(email="orga@example.com")
    req = SimpleNamespace(path="/orga/event/live/")

    exceptions, extra = activate_event(event, user=user, request=req)

    blockers.assert_called_once_with(event, check=False, request=req)
    assert exceptions == []
    assert extra == []
    assert event.is_public is True
```
