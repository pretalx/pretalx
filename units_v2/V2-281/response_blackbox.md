# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-281` (`get_htmx_current_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/helpers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_281_get_htmx_current_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.headers["HX-Current-URL"] | P1: URL cùng host & scheme, không có query → trả về path; P2: URL cùng host & scheme, có query → trả về path?query | P3: thiếu header hoặc chuỗi rỗng "" → None; P4: URL khác host → None; P5: URL dùng http:// khi request.is_secure()=True → None |
| Request.is_secure() | P1: False (cho phép http/https); P2: True (chỉ cho phép https) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-281-BB-01` | Phân hoạch | HX-Current-URL: P1; is_secure: P1 | host='example.com', is_secure=False | HX-Current-URL='http://example.com/orga/events/' | Trả về '/orga/events/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-02` | Phân hoạch | HX-Current-URL: P2; is_secure: P2 | host='example.com', is_secure=True | HX-Current-URL='https://example.com/orga/events/?page=2&q=test' | Trả về '/orga/events/?page=2&q=test' | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-03` | Phân hoạch | HX-Current-URL: P3 | host='example.com', is_secure=False | headers={} (thiếu HX-Current-URL) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-04` | Phân hoạch | HX-Current-URL: P4 | host='example.com', is_secure=False | HX-Current-URL='http://evil.com/phish' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-05` | Phân hoạch | HX-Current-URL: P5; is_secure: P2 | host='example.com', is_secure=True | HX-Current-URL='http://example.com/orga/' | Trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_281_get_htmx_current_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_281_get_htmx_current_url.py
"""V2-281 (get_htmx_current_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.headers["HX-Current-URL"], request.is_secure()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.views.helpers import get_htmx_current_url

def _make_request(url=None, host="example.com", secure=False):
    headers = {} if url is None else {"HX-Current-URL": url}
    return SimpleNamespace(
        headers=headers,
        get_host=lambda: host,
        is_secure=lambda: secure,
    )

def test_V2_281_BB_01_valid_url_without_query():
    req = _make_request(url="http://example.com/orga/events/", secure=False)
    assert get_htmx_current_url(req) == "/orga/events/"

def test_V2_281_BB_02_valid_https_url_with_query():
    req = _make_request(
        url="https://example.com/orga/events/?page=2&q=test", secure=True
    )
    assert get_htmx_current_url(req) == "/orga/events/?page=2&q=test"

def test_V2_281_BB_03_missing_header_returns_none():
    req = _make_request(url=None, secure=False)
    assert get_htmx_current_url(req) is None

def test_V2_281_BB_04_disallowed_host_returns_none():
    req = _make_request(url="http://evil.com/phish", secure=False)
    assert get_htmx_current_url(req) is None

def test_V2_281_BB_05_http_on_secure_request_returns_none():
    req = _make_request(url="http://example.com/orga/", secure=True)
    assert get_htmx_current_url(req) is None
```
