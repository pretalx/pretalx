"""V2-162 (conditional_cache_page) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.method`, `condition`, `timeout`, `cache`, `key_prefix`, `server_timeout`, `headers` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.views import cache as cache_mod
from pretalx.common.views.cache import conditional_cache_page


def test_v2_162_bb_01_non_get_bypasses_cache_and_condition(monkeypatch):
    etag_stub = MagicMock(return_value="cached")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)
    cond = MagicMock(return_value=True)

    @conditional_cache_page(60, condition=cond)
    def view(request, slug):
        return f"direct:{slug}"

    req = SimpleNamespace(method="POST")
    assert view(req, "demo") == "direct:demo"
    cond.assert_not_called()
    etag_stub.assert_not_called()


def test_v2_162_bb_02_get_condition_false_bypasses_cache(monkeypatch):
    etag_stub = MagicMock(return_value="cached")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    @conditional_cache_page(60, condition=lambda request, *a, **kw: False)
    def view(request, slug):
        return f"direct:{slug}"

    req = SimpleNamespace(method="GET")
    assert view(req, "demo") == "direct:demo"
    etag_stub.assert_not_called()


def test_v2_162_bb_03_get_no_condition_uses_etag_cache(monkeypatch):
    etag_stub = MagicMock(return_value="cached_resp")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    def raw_view(request):
        return "direct"

    wrapped = conditional_cache_page(120)(raw_view)
    req = SimpleNamespace(method="GET")

    assert wrapped(req) == "cached_resp"
    etag_stub.assert_called_once_with(
        120,
        cache_alias=None,
        key_prefix=None,
        server_timeout=None,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=raw_view,
        headers=None,
    )


def test_v2_162_bb_04_get_condition_true_forwards_all_options(monkeypatch):
    etag_stub = MagicMock(return_value="cached_full")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    def raw_view(request, pk, flag=False):
        return "direct"

    wrapped = conditional_cache_page(
        30,
        cache="pages",
        key_prefix="pfx",
        condition=lambda request, pk, flag=False: True,
        server_timeout=300,
        headers={"X-Test": "1"},
    )(raw_view)

    req = SimpleNamespace(method="GET")
    assert wrapped(req, 99, flag=True) == "cached_full"
    etag_stub.assert_called_once_with(
        30,
        cache_alias="pages",
        key_prefix="pfx",
        server_timeout=300,
        request=req,
        request_args=(99,),
        request_kwargs={"flag": True},
        handler=raw_view,
        headers={"X-Test": "1"},
    )
