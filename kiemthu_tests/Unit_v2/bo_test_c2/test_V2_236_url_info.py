# V2-236 (url_info) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import Http404

from pretalx.common import context_processors as cp

pytestmark = pytest.mark.unit


def test_V2_236_C2_branch_L26_true_resolve_ok(monkeypatch):
    """Nhánh L26→L31 (Đúng) và nhánh try L32 thành công -> L35."""
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="orga.home"))
    req = SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=["orga"]),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/orga/",
    )
    assert cp.url_info(req) == {"url_name": "orga.home"}


def test_V2_236_C2_branch_L26_true_resolve_http404(monkeypatch):
    """Nhánh L26→L31 (Đúng) và nhánh except Http404 L33–L34 -> L35."""
    def boom(path):
        raise Http404("missing")

    monkeypatch.setattr(cp, "resolve", boom)
    req = SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=["plugins"]),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/plugins/missing/",
    )
    assert cp.url_info(req) == {"url_name": ""}


def test_V2_236_C2_branch_L26_false_returns_empty():
    """Nhánh L26→L36 (Sai): điều kiện if sai -> trả về {}."""
    req = SimpleNamespace(
        resolver_match=None,
        user=SimpleNamespace(is_anonymous=False),
        path_info="/",
    )
    assert cp.url_info(req) == {}
