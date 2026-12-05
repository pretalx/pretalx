# U034 (etag_cache_page) — Bộ test Hộp trắng (C2)
from django.http import HttpResponse
from django.test import RequestFactory
import pytest
from pretalx.common.views import cache as cache_views


pytestmark = pytest.mark.unit

class _DummyCache:
    def __init__(self, initial=None):
        self.store = dict(initial or {})

    def get(self, key):
        return self.store.get(key)

    def set(self, key, value, timeout=None):
        self.store[key] = value

def _patch_cache_helpers(
    monkeypatch,
    *,
    dummy_cache=None,
    cache_key="ck",
    learned_key="learned-ck",
    should_cache_result=True,
):
    dummy_cache = dummy_cache or _DummyCache()
    monkeypatch.setattr(cache_views, "caches", {"default": dummy_cache})
    monkeypatch.setattr(cache_views, "get_cache_key", lambda *a, **kw: cache_key)
    monkeypatch.setattr(cache_views, "learn_cache_key", lambda *a, **kw: learned_key)
    monkeypatch.setattr(cache_views, "should_cache", lambda *a, **kw: should_cache_result)
    monkeypatch.setattr(
        cache_views,
        "cache_page",
        lambda **kw: lambda fn: lambda req, *args, **kwargs: fn(req, *args, **kwargs),
    )
    return dummy_cache


def test_etag_cache_page_returns_304_on_matching_cached_etag(monkeypatch):
    dummy_cache = _DummyCache({"ck_etag": "abc123"})
    _patch_cache_helpers(monkeypatch, dummy_cache=dummy_cache, cache_key="ck")
    request = RequestFactory().get("/", HTTP_IF_NONE_MATCH='"abc123"')

    response = cache_views.etag_cache_page(
        60,
        key_prefix=lambda req: "dyn",
        request=request,
        request_args=(),
        request_kwargs={},
        handler=lambda req: HttpResponse("fresh"),
        headers={"X-Custom": "1"},
    )

    assert response.status_code == 304
    assert response["X-Custom"] == "1"


def test_etag_cache_page_returns_cached_response_when_no_etag_match(monkeypatch):
    cached = HttpResponse("cached-body")
    dummy_cache = _DummyCache({"ck": cached, "ck_etag": "old-etag"})
    _patch_cache_helpers(monkeypatch, dummy_cache=dummy_cache, cache_key="ck")
    request = RequestFactory().get("/", HTTP_IF_NONE_MATCH='"different"')

    response = cache_views.etag_cache_page(
        60,
        key_prefix="static",
        request=request,
        request_args=(),
        request_kwargs={},
        handler=lambda req: HttpResponse("fresh"),
    )

    assert response.content == b"cached-body"


def test_etag_cache_page_skips_caching_when_should_cache_false(monkeypatch):
    dummy_cache = _DummyCache()
    _patch_cache_helpers(
        monkeypatch,
        dummy_cache=dummy_cache,
        cache_key=None,
        should_cache_result=False,
    )
    request = RequestFactory().get("/")

    response = cache_views.etag_cache_page(
        60,
        request=request,
        request_args=(),
        request_kwargs={},
        handler=lambda req: HttpResponse("uncached"),
    )

    assert response.content == b"uncached"
    assert "ETag" not in response


def test_etag_cache_page_recomputes_etag_and_returns_304_when_matches_request(monkeypatch):
    dummy_cache = _DummyCache()
    _patch_cache_helpers(
        monkeypatch,
        dummy_cache=dummy_cache,
        cache_key=None,
        learned_key="learned",
    )
    body_response = HttpResponse("same-content")
    expected_etag = cache_views.get_etag(body_response)
    request = RequestFactory().get("/", HTTP_IF_NONE_MATCH=f'"{expected_etag}"')

    response = cache_views.etag_cache_page(
        60,
        request=request,
        request_args=(),
        request_kwargs={},
        handler=lambda req: HttpResponse("same-content"),
    )

    assert response.status_code == 304
    assert dummy_cache.store["learned_etag"] == expected_etag


def test_etag_cache_page_keeps_existing_etag_and_sets_header(monkeypatch):
    dummy_cache = _DummyCache({"ck_etag": "existing-etag"})
    _patch_cache_helpers(monkeypatch, dummy_cache=dummy_cache, cache_key="ck")
    request = RequestFactory().get("/")

    response = cache_views.etag_cache_page(
        60,
        request=request,
        request_args=(),
        request_kwargs={},
        handler=lambda req: HttpResponse("fresh"),
    )

    assert response.status_code == 200
    assert response["ETag"] == '"existing-etag"'
