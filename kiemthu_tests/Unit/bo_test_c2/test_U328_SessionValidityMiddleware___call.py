# U328 (SessionValidityMiddleware.__call__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import BadRequest
from django.http import HttpResponse
from django.test import RequestFactory
from pretalx.common.middleware import security as security_mod


pytestmark = pytest.mark.unit


def test_session_validity_middleware_call_branches(monkeypatch):
    downstream = HttpResponse("downstream")
    mw = security_mod.SessionValidityMiddleware(lambda req: downstream)
    request = RequestFactory().get("/orga/")

    gate_resp = HttpResponse("gated", status=401)
    monkeypatch.setattr(mw, "_gate", lambda req: gate_resp)
    assert mw(request) is gate_resp

    monkeypatch.setattr(mw, "_gate", lambda req: None)
    assert mw(request) is downstream
