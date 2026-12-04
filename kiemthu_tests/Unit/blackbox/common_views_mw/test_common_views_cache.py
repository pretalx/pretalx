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


def test_U034_BB_01():
    req = _rf.get("/democon/schedule/")
    handler = Mock(return_value=HttpResponse(b"hello", status=200))
    resp = etag_cache_page(
        60,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=handler,
    )
    handler.assert_called_once()
    assert resp.status_code == 200
    assert resp["ETag"] == f'"{_HELLO_MD5}"'
    assert "max-age=60" in resp["Cache-Control"]
    cache_key = get_cache_key(req, None, "GET")
    assert caches["default"].get(f"{cache_key}_etag") == _HELLO_MD5


def test_U034_BB_02():
    req1 = _rf.get("/democon/schedule/")
    etag_cache_page(
        60,
        request=req1,
        request_args=(),
        request_kwargs={},
        handler=lambda r: HttpResponse(b"hello", status=200),
    )
    req2 = _rf.get(
        "/democon/schedule/", headers={"If-None-Match": f'"{_HELLO_MD5}"'}
    )
    handler2 = Mock()
    resp = etag_cache_page(
        60,
        headers={"X-Test": "1"},
        request=req2,
        request_args=(),
        request_kwargs={},
        handler=handler2,
    )
    assert isinstance(resp, HttpResponseNotModified)
    assert resp.status_code == 304
    assert resp["X-Test"] == "1"
    assert "max-age=60" in resp["Cache-Control"]
    handler2.assert_not_called()


def test_U034_BB_03(mocker):
    req = _rf.get("/democon/schedule/", headers={"If-None-Match": "xyz"})
    cache_key = learn_cache_key(req, HttpResponse(b"hello"), 60, "p1")
    caches["default"].delete(cache_key)
    caches["default"].set(f"{cache_key}_etag", "abc", timeout=3600)
    spy_set = mocker.spy(caches["default"], "set")
    key_prefix = Mock(return_value="p1")
    handler = Mock(return_value=HttpResponse(b"hello", status=200))
    resp = etag_cache_page(
        60,
        server_timeout=3600,
        key_prefix=key_prefix,
        request=req,
        request_args=("x",),
        request_kwargs={"event": "democon"},
        handler=handler,
    )
    key_prefix.assert_called_once_with(req, "x", event="democon")
    handler.assert_called_once()
    assert resp.status_code == 200
    assert resp["ETag"] == f'"{_HELLO_MD5}"'
    assert "max-age=60" in resp["Cache-Control"]
    spy_set.assert_any_call(f"{cache_key}_etag", _HELLO_MD5, timeout=3600)


@override_settings(
    CACHES={
        "default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "def"},
        "other": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "oth"},
    }
)
@pytest.mark.xfail(
    reason="NGHI LỖI: etag_cache_page truyền chuỗi alias vào get_cache_key(cache=...) "
    "vốn cần đối tượng cache -> AttributeError khi cache_alias khác None",
    strict=True,
)
def test_U034_BB_04():
    req = _rf.get("/democon/schedule/")
    etag_cache_page(
        60,
        cache_alias="other",
        request=req,
        request_args=(),
        request_kwargs={},
        handler=lambda r: HttpResponse(b"cached", status=200),
    )
    handler2 = Mock()
    resp = etag_cache_page(
        60,
        cache_alias="other",
        request=req,
        request_args=(),
        request_kwargs={},
        handler=handler2,
    )
    assert resp.status_code == 200
    assert "max-age=60" in resp["Cache-Control"]
    handler2.assert_not_called()
    assert get_cache_key(req, None, "GET", cache=caches["default"]) is None


def test_U034_BB_05():
    req = _rf.get("/democon/schedule/")
    resp = etag_cache_page(
        60,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=lambda r: HttpResponse(b"err", status=500),
    )
    assert resp.status_code == 500
    assert "ETag" not in resp
    assert "max-age=60" in resp["Cache-Control"]
    assert get_cache_key(req, None, "GET") is None


def test_U034_BB_06():
    req = _rf.get("/democon/schedule/")
    resp = etag_cache_page(
        60,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=lambda r: StreamingHttpResponse(iter([b"a", b"b"])),
    )
    assert "ETag" not in resp
    assert get_cache_key(req, None, "GET") is None


def test_U034_BB_07():
    req = _rf.get("/democon/schedule/")

    def handler(r):
        resp = HttpResponse(b"priv", status=200)
        resp["Cache-Control"] = "private"
        return resp

    resp = etag_cache_page(
        60,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=handler,
    )
    assert "ETag" not in resp
    assert get_cache_key(req, None, "GET") is None


@pytest.mark.parametrize(
    "timeout, server_timeout, expected_max_age, expected_cache_timeout",
    [
        (60, 0, "max-age=60", 60),
        (0, None, "max-age=0", None),
        pytest.param(
            60, 1, "max-age=60", 1,
            marks=pytest.mark.xfail(
                reason="NGHI LỖI: cache_page(server_timeout) đặt max-age=1 trước, "
                "patch_response_headers giữ giá trị nhỏ hơn nên client nhận max-age=1 "
                "thay vì timeout=60 như docstring mô tả",
                strict=True,
            ),
        ),
        (1, None, "max-age=1", 1),
    ],
    ids=["U034-BB-08", "U034-BB-09", "U034-BB-10", "U034-BB-11"],
)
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
