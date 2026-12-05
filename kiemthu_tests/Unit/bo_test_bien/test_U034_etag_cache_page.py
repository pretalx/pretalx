# U034 (etag_cache_page) — Bộ test Biên & Cận biên


import hashlib


from unittest.mock import Mock


import pytest


from django.core.cache import caches


from django.http import HttpResponse, HttpResponseNotModified, StreamingHttpResponse


from django.test import RequestFactory, override_settings


from django.utils.cache import get_cache_key, learn_cache_key


from pretalx.common.views.cache import etag_cache_page


_rf = RequestFactory()


_HELLO_MD5 = hashlib.md5(b"hello").hexdigest()


@pytest.mark.parametrize('timeout, server_timeout, expected_max_age, expected_cache_timeout', [(60, 0, 'max-age=60', 60), (0, None, 'max-age=0', None), pytest.param(60, 1, 'max-age=60', 1, marks=pytest.mark.xfail(reason='NGHI LỖI: cache_page(server_timeout) đặt max-age=1 trước, patch_response_headers giữ giá trị nhỏ hơn nên client nhận max-age=1 thay vì timeout=60 như docstring mô tả', strict=True)), (1, None, 'max-age=1', 1)], ids=['U034-BB-08', 'U034-BB-09', 'U034-BB-10', 'U034-BB-11'])
def test_etag_cache_page_timeout_boundaries(
    mocker, timeout, server_timeout, expected_max_age, expected_cache_timeout
):
    req = _rf.get("/democon/schedule/")
    spy_set = mocker.spy(caches["default"], "set")
    resp = etag_cache_page(
        timeout,
        server_timeout=server_timeout,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=lambda r: HttpResponse(b"hello", status=200),
    )
    assert expected_max_age in resp["Cache-Control"]
    if expected_cache_timeout is None:
        return
    cache_key = get_cache_key(req, None, "GET")
    spy_set.assert_any_call(
        f"{cache_key}_etag", _HELLO_MD5, timeout=expected_cache_timeout
    )


def test_U034_BB_12():
    req = _rf.get("/democon/schedule/")
    resp = etag_cache_page(
        60,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=lambda r: HttpResponse(b"", status=304),
    )
    assert "ETag" in resp
    cache_key = get_cache_key(req, None, "GET")
    assert caches["default"].get(f"{cache_key}_etag") is not None
