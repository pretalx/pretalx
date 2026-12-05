from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.views import cache as cache_mod
from pretalx.common.views.cache import conditional_cache_page


def test_c2_l49_true_non_get_method(monkeypatch):
    """Nhánh L49->L50 (Đúng): request.method != 'GET' gọi trực tiếp func."""
    etag_stub = MagicMock()
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    handler = MagicMock(return_value="post_ok")
    wrapped = conditional_cache_page(60)(handler)
    req = SimpleNamespace(method="POST")

    assert wrapped(req, 1, k="v") == "post_ok"
    handler.assert_called_once_with(req, 1, k="v")
    etag_stub.assert_not_called()


def test_c2_l51_true_condition_returns_false(monkeypatch):
    """Nhánh L49->L51 (Sai) và L51->L52 (Đúng): GET nhưng condition trả về False."""
    etag_stub = MagicMock()
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    cond = MagicMock(return_value=False)
    handler = MagicMock(return_value="uncached")
    wrapped = conditional_cache_page(60, condition=cond)(handler)
    req = SimpleNamespace(method="GET")

    assert wrapped(req, "a") == "uncached"
    cond.assert_called_once_with(req, "a")
    handler.assert_called_once_with(req, "a")
    etag_stub.assert_not_called()


def test_c2_l51_false_condition_is_none(monkeypatch):
    """Nhánh L49->L51 (Sai) và L51->L54 (Sai qua condition=None): gọi etag_cache_page."""
    etag_stub = MagicMock(return_value="cached_none_cond")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    handler = MagicMock()
    wrapped = conditional_cache_page(45)(handler)
    req = SimpleNamespace(method="GET")

    assert wrapped(req) == "cached_none_cond"
    handler.assert_not_called()
    etag_stub.assert_called_once()


def test_c2_l51_false_condition_returns_true(monkeypatch):
    """Nhánh L49->L51 (Sai) và L51->L54 (Sai qua condition trả về True): gọi etag_cache_page."""
    etag_stub = MagicMock(return_value="cached_true_cond")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    cond = MagicMock(return_value=True)
    handler = MagicMock()
    wrapped = conditional_cache_page(45, condition=cond)(handler)
    req = SimpleNamespace(method="GET")

    assert wrapped(req, 7, x=2) == "cached_true_cond"
    cond.assert_called_once_with(req, 7, x=2)
    handler.assert_not_called()
    etag_stub.assert_called_once_with(
        45,
        cache_alias=None,
        key_prefix=None,
        server_timeout=None,
        request=req,
        request_args=(7,),
        request_kwargs={"x": 2},
        handler=handler,
        headers=None,
    )
