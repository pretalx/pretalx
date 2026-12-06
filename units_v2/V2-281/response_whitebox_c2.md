# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-281` (`get_htmx_current_url`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/helpers.py` (dòng 35–42)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_281_get_htmx_current_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-281-WB-01 | `START → 1 → 2 → EXIT` | L37→L40 (Đúng) |
| P2 | V2-281-WB-02 | `START → 1 → 3 → EXIT` | L37→L41 (Sai) |
| P3 | V2-281-WB-03 | `START → 1 → 2 → EXIT` | L37→L40 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-281-WB-01 | P1 | `test_c2_branch_invalid_disallowed_host_or_scheme` | Gọi `test_c2_branch_invalid_disallowed_host_or_scheme` | assert get_htmx_current_url(_make_request({'HX-Current-URL': 'https://other.com/a'}, secure=True)) is None; assert get_htmx_current_url(_make_request({'HX-Current-URL': 'http://example.com/a'}, secure=True)) is None | L37→L40 (Đúng) | Pass |
| V2-281-WB-02 | P2 | `test_c2_branch_valid_url_without_and_with_query` | req_no_q = _make_request({'HX-Current-URL': 'http://example.com/path/only'}); req_with_q = _make_request({'HX-Current-URL': 'http://example.com/path?a=1&b=2'}) | assert get_htmx_current_url(req_no_q) == '/path/only'; assert get_htmx_current_url(req_with_q) == '/path?a=1&b=2' | L37→L41 (Sai) | Pass |
| V2-281-WB-03 | P3 | `test_c2_branch_invalid_missing_or_empty_url` | Gọi `test_c2_branch_invalid_missing_or_empty_url` | assert get_htmx_current_url(_make_request({})) is None; assert get_htmx_current_url(_make_request({'HX-Current-URL': ''})) is None | L37→L40 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_281_get_htmx_current_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_281_get_htmx_current_url.py
# V2-281 (get_htmx_current_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from pretalx.common.views.helpers import get_htmx_current_url

pytestmark = pytest.mark.unit


def _make_request(headers, host="example.com", secure=False):
    return SimpleNamespace(
        headers=headers,
        get_host=lambda: host,
        is_secure=lambda: secure,
    )


def test_c2_branch_invalid_missing_or_empty_url():
    # Phủ nhánh L37→L40 (Đúng) khi không có url hoặc rỗng
    assert get_htmx_current_url(_make_request({})) is None
    assert get_htmx_current_url(_make_request({"HX-Current-URL": ""})) is None


def test_c2_branch_invalid_disallowed_host_or_scheme():
    # Phủ nhánh L37→L40 (Đúng) khi url_has_allowed_host_and_scheme trả về False
    assert (
        get_htmx_current_url(
            _make_request({"HX-Current-URL": "https://other.com/a"}, secure=True)
        )
        is None
    )
    assert (
        get_htmx_current_url(
            _make_request({"HX-Current-URL": "http://example.com/a"}, secure=True)
        )
        is None
    )


def test_c2_branch_valid_url_without_and_with_query():
    # Phủ nhánh L37→L41 (Sai) và cả hai vế biểu thức điều kiện dòng 42
    req_no_q = _make_request({"HX-Current-URL": "http://example.com/path/only"})
    assert get_htmx_current_url(req_no_q) == "/path/only"

    req_with_q = _make_request({"HX-Current-URL": "http://example.com/path?a=1&b=2"})
    assert get_htmx_current_url(req_with_q) == "/path?a=1&b=2"
```
