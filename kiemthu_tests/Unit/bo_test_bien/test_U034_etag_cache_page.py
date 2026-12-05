# U034 (etag_cache_page) — Bộ test Biên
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


@pytest.mark.parametrize('timeout, server_timeout, expected_max_age, expected_cache_timeout', [(60, 0, 'max-age=60', 60), (0, None, 'max-age=0', None)], ids=['U034-BB-08', 'U034-BB-09'])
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
