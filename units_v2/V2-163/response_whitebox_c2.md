# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-163` (`error_view`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/errors.py` (dòng 106–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_163_error_view.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-163-WB-01 | `START → 1 → 3 → 5 → EXIT` | L109→L111 (Sai); L111→L113 (Sai) |
| P2 | V2-163-WB-02 | `START → 1 → 3 → 5 → EXIT` | L109→L111 (Sai); L111→L113 (Sai) |
| P3 | V2-163-WB-03 | `START → 1 → 3 → 5 → EXIT` | L109→L111 (Sai); L111→L113 (Sai) |
| P4 | V2-163-WB-04 | `START → 1 → 2 → EXIT` | L109→L110 (Đúng) |
| P5 | V2-163-WB-05 | `START → 1 → 3 → 4 → EXIT` | L109→L111 (Sai); L111→L112 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-163-WB-01 | P1 | `test_V2_163_c2_4xx_returns_wrapper_calling_handler[400-handle_400-SuspiciousOperation]` | Tham số (status_code, handler_attr, exc_cls) = (400, 'handle_400', SuspiciousOperation); captured = {}; view_fn = error_view(status_code); req = SimpleNamespace(path=f'/{status_code}') (+1 thiết lập) | assert result == f'handled-{status_code}'; assert captured['request'] is req; assert isinstance(captured['exception'], exc_cls) | L109→L111 (Sai); L111→L113 (Sai) | Pass |
| V2-163-WB-02 | P2 | `test_V2_163_c2_4xx_returns_wrapper_calling_handler[403-handle_403-PermissionDenied]` | Tham số (status_code, handler_attr, exc_cls) = (403, 'handle_403', PermissionDenied); captured = {}; view_fn = error_view(status_code); req = SimpleNamespace(path=f'/{status_code}') (+1 thiết lập) | assert result == f'handled-{status_code}'; assert captured['request'] is req; assert isinstance(captured['exception'], exc_cls) | L109→L111 (Sai); L111→L113 (Sai) | Pass |
| V2-163-WB-03 | P3 | `test_V2_163_c2_4xx_returns_wrapper_calling_handler[404-handle_404-Http404]` | Tham số (status_code, handler_attr, exc_cls) = (404, 'handle_404', Http404); captured = {}; view_fn = error_view(status_code); req = SimpleNamespace(path=f'/{status_code}') (+1 thiết lập) | assert result == f'handled-{status_code}'; assert captured['request'] is req; assert isinstance(captured['exception'], exc_cls) | L109→L111 (Sai); L111→L113 (Sai) | Pass |
| V2-163-WB-04 | P4 | `test_V2_163_c2_csrf_4031_returns_handle_csrf_failure` | Gọi `test_V2_163_c2_csrf_4031_returns_handle_csrf_failure` | assert error_view(4031) is error_views.handle_csrf_failure | L109→L110 (Đúng) | Pass |
| V2-163-WB-05 | P5 | `test_V2_163_c2_500_returns_handle_500` | Gọi `test_V2_163_c2_500_returns_handle_500` | assert error_view(500) is error_views.handle_500 | L109→L111 (Sai); L111→L112 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_163_error_view.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_163_error_view.py
"""V2-163 (error_view) — Bộ test Hộp trắng (C2) đạt 100% nhánh (4/4 nhánh).

Kiểm thử trực tiếp `pretalx.common.views.errors.error_view(status_code)`:
  - Nhánh L109→L110 (Đúng): status_code == 4031 → trả về handle_csrf_failure
  - Nhánh L109→L111 (Sai) + L111→L112 (Đúng): status_code == 500 → trả về handle_500
  - Nhánh L109→L111 (Sai) + L111→L113 (Sai): status_code ∈ {400, 403, 404} → trả về
    hàm bao error_view_function gọi handler tương ứng kèm ngoại lệ tương ứng.
"""

from types import SimpleNamespace

import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404

from pretalx.common.views import errors as error_views
from pretalx.common.views.errors import error_view

pytestmark = pytest.mark.unit


def test_V2_163_c2_csrf_4031_returns_handle_csrf_failure():
    """Phủ nhánh L109→L110 (Đúng): status_code == 4031."""
    assert error_view(4031) is error_views.handle_csrf_failure


def test_V2_163_c2_500_returns_handle_500():
    """Phủ nhánh L109→L111 (Sai) và L111→L112 (Đúng): status_code == 500."""
    assert error_view(500) is error_views.handle_500


@pytest.mark.parametrize(
    ("status_code", "handler_attr", "exc_cls"),
    [
        (400, "handle_400", SuspiciousOperation),
        (403, "handle_403", PermissionDenied),
        (404, "handle_404", Http404),
    ],
)
def test_V2_163_c2_4xx_returns_wrapper_calling_handler(
    monkeypatch, status_code, handler_attr, exc_cls
):
    """Phủ nhánh L109→L111 (Sai) và L111→L113 (Sai): status_code 400/403/404."""
    captured = {}

    def fake_handler(request, exception=None):
        captured["request"] = request
        captured["exception"] = exception
        return f"handled-{status_code}"

    monkeypatch.setattr(error_views, handler_attr, fake_handler)
    view_fn = error_view(status_code)
    req = SimpleNamespace(path=f"/{status_code}")

    result = view_fn(req)

    assert result == f"handled-{status_code}"
    assert captured["request"] is req
    assert isinstance(captured["exception"], exc_cls)
```
