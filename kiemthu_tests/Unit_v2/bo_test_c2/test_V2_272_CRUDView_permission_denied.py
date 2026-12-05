# V2-272 (CRUDView.permission_denied) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404

from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L341_L346_returns_login_redirect(monkeypatch):
    sentinel = object()
    captured = []
    monkeypatch.setattr(
        generic_module,
        "get_login_redirect",
        lambda req: (captured.append(req) or sentinel),
    )
    request = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        user=SimpleNamespace(is_anonymous=True),
        resolver_match=SimpleNamespace(namespaces=["cfp", "event"]),
    )
    view = SimpleNamespace(request=request)

    assert CRUDView.permission_denied(view) is sentinel
    assert captured == [request]


def test_c2_branch_L341_L347_raises_http404():
    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=True),
        resolver_match=SimpleNamespace(namespaces=["cfp"]),
    )
    view = SimpleNamespace(request=request)

    with pytest.raises(Http404):
        CRUDView.permission_denied(view)
