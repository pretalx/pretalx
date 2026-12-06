# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-209` (`api_exception_handler`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/exceptions.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_209_api_exception_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Exc | P1: thuộc exceptions.APIException (ví dụ ValidationError, PermissionDenied); P2: ngoại lệ không thuộc APIException (ví dụ ValueError, Http404) | — |
| Context | P1: dict ngữ cảnh DRF ({} hoặc chứa view/request) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-209-BB-01` | Phân hoạch | exc: P1; context: P1 | Theo dõi logger.debug | api_exception_handler(exceptions.PermissionDenied("Forbidden"), {}) | Ghi logger.debug với status_code=403 và JSON của detail; trả về DRF Response mã 403 | Đúng như kết quả mong đợi | **Pass** |
| `V2-209-BB-02` | Phân hoạch | exc: P1 (detail dạng dict); context: P1 | Theo dõi logger.debug | api_exception_handler(exceptions.ValidationError({"name": ["Required"]}), {"view": None}) | Ghi logger.debug với status_code=400 và JSON dict detail; trả về DRF Response mã 400 | Đúng như kết quả mong đợi | **Pass** |
| `V2-209-BB-03` | Phân hoạch | exc: P2; context: P1 | Theo dõi logger.debug | api_exception_handler(ValueError("boom"), {}) | Không gọi logger.debug; trả về None từ exception_handler | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_209_api_exception_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_209_api_exception_handler.py
"""V2-209 (api_exception_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): exc, context
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json

from unittest.mock import MagicMock

import pytest

from rest_framework import exceptions

from pretalx.api import exceptions as api_exceptions

from pretalx.api.exceptions import api_exception_handler

pytestmark = pytest.mark.unit

def test_V2_209_BB_01(monkeypatch):
    debug_mock = MagicMock()
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)
    exc = exceptions.PermissionDenied("Forbidden")

    response = api_exception_handler(exc, {})

    assert response is not None
    assert response.status_code == 403
    debug_mock.assert_called_once_with(
        "API Exception [%s]: %s", 403, json.dumps(exc.detail)
    )

def test_V2_209_BB_02(monkeypatch):
    debug_mock = MagicMock()
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)
    exc = exceptions.ValidationError({"name": ["Required"]})

    response = api_exception_handler(exc, {"view": None})

    assert response is not None
    assert response.status_code == 400
    debug_mock.assert_called_once_with(
        "API Exception [%s]: %s", 400, json.dumps(exc.detail)
    )

def test_V2_209_BB_03(monkeypatch):
    debug_mock = MagicMock()
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)

    response = api_exception_handler(ValueError("boom"), {})

    assert response is None
    debug_mock.assert_not_called()
```
