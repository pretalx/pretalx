# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-340` (`ComposeMailBaseView.handle_task_success`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_340_ComposeMailBaseView_handle_task_success.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số email tạo thất bại (`result["render_failures"]`) | Số nguyên (bước nhảy 1) | 5 | 0 (không cảnh báo, không thể < 0); 1 (cảnh báo số ít); 2 (cảnh báo số nhiều) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Yêu cầu HTTP (request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Yêu cầu HTTP (request) | P1: đối tượng yêu cầu HTTP hợp lệ | Không có |
| Giá trị lỗi kết xuất trong kết quả (result) | P1: không có khóa hoặc bằng 0; P2: bằng 1 (cảnh báo số ít); P3: từ 2 trở lên (cảnh báo số nhiều) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-340-BB-01` | Phân hoạch | result: P1 (không có key "render_failures") | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {}) | Gọi super().handle_task_success(request, {}), không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-02` | Phân hoạch | result: P1 (render_failures == 0) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 0}) | Gọi super().handle_task_success, không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-03` | Phân hoạch | result: P2 (render_failures == 1) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 1}) | Gọi super().handle_task_success và messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-04` | Phân hoạch | result: P3 (render_failures >= 2) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 5}) | Gọi super().handle_task_success và messages.warning(request, "Could not generate 5 emails, most likely because their sessions have not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-05` | Biên | render_failures = 0 (biên không cảnh báo, P1) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 0}) | Không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-06` | Cận biên | render_failures = 1 (cận biên trên của 0 / biên số ít, P2) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 1}) | Gọi messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-07` | Cận biên | render_failures = 2 (cận biên trên của 1 / biên số nhiều, P3) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 2}) | Gọi messages.warning(request, "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_340_ComposeMailBaseView_handle_task_success.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_340_ComposeMailBaseView_handle_task_success.py
"""V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): result["render_failures"]
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request, result
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.utils.translation import override
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _run(monkeypatch, result):
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    with override("en"):
        view.handle_task_success(req, result)

    return req, super_mock, warn_mock

def test_v2_340_bb_01_missing_render_failures_key(monkeypatch):
    """V2-340-BB-01: result không có key 'render_failures' -> không cảnh báo."""
    req, super_mock, warn_mock = _run(monkeypatch, {})
    super_mock.assert_called_once_with(req, {})
    warn_mock.assert_not_called()

def test_v2_340_bb_02_zero_render_failures(monkeypatch):
    """V2-340-BB-02: render_failures == 0 -> không cảnh báo."""
    result = {"render_failures": 0}
    req, super_mock, warn_mock = _run(monkeypatch, result)
    super_mock.assert_called_once_with(req, result)
    warn_mock.assert_not_called()

def test_v2_340_bb_03_single_render_failure(monkeypatch):
    """V2-340-BB-03: render_failures == 1 -> cảnh báo số ít."""
    result = {"render_failures": 1}
    req, super_mock, warn_mock = _run(monkeypatch, result)
    super_mock.assert_called_once_with(req, result)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate one email, most likely because the session has not been scheduled yet.",
    )

def test_v2_340_bb_04_multiple_render_failures(monkeypatch):
    """V2-340-BB-04: render_failures >= 2 (5) -> cảnh báo số nhiều."""
    result = {"render_failures": 5}
    req, super_mock, warn_mock = _run(monkeypatch, result)
    super_mock.assert_called_once_with(req, result)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 5 emails, most likely because their sessions have not been scheduled yet.",
    )

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_bva(monkeypatch, count):
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()
    result = {"render_failures": count}

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    with override("en"):
        view.handle_task_success(req, result)

    super_mock.assert_called_once_with(req, result)
    return req, warn_mock

def test_v2_340_bb_05_boundary_zero(monkeypatch):
    """V2-340-BB-05 (Biên): render_failures = 0 -> không cảnh báo."""
    _, warn_mock = _run_bva(monkeypatch, 0)
    warn_mock.assert_not_called()

def test_v2_340_bb_06_near_boundary_one(monkeypatch):
    """V2-340-BB-06 (Cận biên): render_failures = 1 (0+1 / biên số ít) -> cảnh báo số ít."""
    req, warn_mock = _run_bva(monkeypatch, 1)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate one email, most likely because the session has not been scheduled yet.",
    )

def test_v2_340_bb_07_near_boundary_two(monkeypatch):
    """V2-340-BB-07 (Cận biên): render_failures = 2 (1+1 / biên số nhiều) -> cảnh báo số nhiều."""
    req, warn_mock = _run_bva(monkeypatch, 2)
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.",
    )
```
