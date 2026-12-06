# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-163` (`error_view`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/errors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_163_error_view.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã trạng thái (status_code) | Số nguyên (bước nhảy 1) | 404 | quanh 400: 399, 400, 401; quanh 403 và 404: 402, 403, 404, 405; quanh 500: 499, 500, 501; quanh 4031: 4030, 4031, 4032 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã trạng thái (status_code) | P1: 4031 → trả về handle_csrf_failure; P2: 500 → trả về handle_500; P3: 400 hoặc 403 hoặc 404 → trả về hàm xử lý lỗi tương ứng | P4: mã khác (vd 399, 401, 402, 405, 418, 499, 501, 4030, 4032) → ném KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-163-BB-01` | Phân hoạch | status_code: P1 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-02` | Phân hoạch | status_code: P2 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-03` | Phân hoạch | status_code: P3 | - | error_view(404)(request) | Hàm trả về gọi handle_404(request, exception=Http404()); response status 404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-04` | Phân hoạch | status_code: P4 | - | error_view(418) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-05` | Biên | status_code: 4031 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-06` | Biên | status_code: 500 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-07` | Biên | status_code: 400 | - | error_view(400)(request) | Hàm trả về gọi handle_400 với exception SuspiciousOperation; response status 400 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-08` | Biên | status_code: 403 | - | error_view(403)(request) | Gọi handle_403(request, exception=PermissionDenied()); response status 403 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-09` | Biên | status_code: 404 | - | error_view(404)(request, 'x', a=1) | Gọi handle_404 với Http404 (args/kwargs bị bỏ qua); response status 404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-10` | Cận biên | status_code: 4030, 4032 | - | error_view(4030), error_view(4032) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-11` | Cận biên | status_code: 499, 501 | - | error_view(499), error_view(501) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-12` | Cận biên | status_code: 399, 401, 402, 405 | - | error_view(399), error_view(401), error_view(402), error_view(405) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_163_error_view.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_163_error_view.py
"""V2-163 (error_view) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): status_code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404
from django.test import RequestFactory
from pretalx.common.views.errors import (
    error_view,
    handle_500,
    handle_csrf_failure,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()

@pytest.mark.parametrize('code, expected_fn', [(4031, handle_csrf_failure), (500, handle_500)], ids=['V2-163-BB-01', 'V2-163-BB-02'])
def test_error_view_direct_handlers(code, expected_fn):
    assert error_view(code) is expected_fn

@pytest.mark.parametrize('code, target, exc_type, call_args, call_kwargs', [(404, 'handle_404', Http404, (), {})], ids=['V2-163-BB-03'])
def test_error_view_wrapped_handlers(
    mocker, code, target, exc_type, call_args, call_kwargs
):
    req = _rf.get("/")
    spy = mocker.spy(__import__("pretalx.common.views.errors", fromlist=[target]), target)
    resp = error_view(code)(req, *call_args, **call_kwargs)
    spy.assert_called_once()
    assert isinstance(spy.call_args.kwargs["exception"], exc_type)
    assert resp.status_code == code

@pytest.mark.parametrize('codes', [(418,)], ids=['V2-163-BB-04'])
def test_error_view_unsupported_codes(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('code, expected_fn', [(4031, handle_csrf_failure), (500, handle_500)], ids=['V2-163-BB-05', 'V2-163-BB-06'])
def test_error_view_direct_handlers_bva(code, expected_fn):
    assert error_view(code) is expected_fn

@pytest.mark.parametrize('code, target, exc_type, call_args, call_kwargs', [(400, 'handle_400', SuspiciousOperation, (), {}), (403, 'handle_403', PermissionDenied, (), {}), (404, 'handle_404', Http404, ('x',), {'a': 1})], ids=['V2-163-BB-07', 'V2-163-BB-08', 'V2-163-BB-09'])
def test_error_view_wrapped_handlers_bva(
    mocker, code, target, exc_type, call_args, call_kwargs
):
    req = _rf.get("/")
    spy = mocker.spy(__import__("pretalx.common.views.errors", fromlist=[target]), target)
    resp = error_view(code)(req, *call_args, **call_kwargs)
    spy.assert_called_once()
    assert isinstance(spy.call_args.kwargs["exception"], exc_type)
    assert resp.status_code == code

@pytest.mark.parametrize('codes', [(4030, 4032), (499, 501), (399, 401, 402, 405)], ids=['V2-163-BB-10', 'V2-163-BB-11', 'V2-163-BB-12'])
def test_error_view_unsupported_codes_bva(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)
```
