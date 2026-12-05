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
