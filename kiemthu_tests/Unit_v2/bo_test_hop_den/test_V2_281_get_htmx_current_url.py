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
