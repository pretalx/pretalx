# V2-166 (redirect_view) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core import signing
from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect
from pretalx.common.views import redirect as redirect_mod
from pretalx.common.views.redirect import redirect_view

pytestmark = pytest.mark.unit


def _sign(url):
    return signing.Signer(salt="safe-redirect").sign(url)


def _req(url_param=None):
    get_dict = {} if url_param is None else {"url": url_param}
    return SimpleNamespace(GET=get_dict)


def test_c2_except_bad_signature():
    # Phủ nhánh ngoại lệ L35-36: signing.BadSignature
    resp = redirect_view(_req("invalid-sig"))
    assert isinstance(resp, HttpResponseBadRequest)


def test_c2_branch_disallowed_scheme():
    # Phủ nhánh 1: L40->L41 (scheme có giá trị và không nằm trong whitelist)
    resp = redirect_view(_req(_sign("data:text/html,hello")))
    assert isinstance(resp, HttpResponseBadRequest)


def test_c2_branch_allowed_scheme_not_samesite(monkeypatch):
    # Phủ nhánh 2: L40->L43 (Sai) và nhánh 3: L43->L44 (not _is_samesite_referer Đúng)
    monkeypatch.setattr(redirect_mod, "_is_samesite_referer", lambda r: False)
    rendered = {}

    def fake_render(request, template, context):
        rendered["template"] = template
        rendered["context"] = context
        return HttpResponse("confirm")

    monkeypatch.setattr(redirect_mod, "render", fake_render)
    resp = redirect_view(_req(_sign("ftp://files.example.com/a")))
    assert resp.status_code == 200
    assert rendered["template"] == "common/redirect.html"
    assert rendered["context"]["hostname"] == "files.example.com"


def test_c2_branch_allowed_scheme_samesite(monkeypatch):
    # Phủ nhánh 2: L40->L43 (Sai) và nhánh 4: L43->L51 (not _is_samesite_referer Sai)
    monkeypatch.setattr(redirect_mod, "_is_samesite_referer", lambda r: True)
    resp = redirect_view(_req(_sign("https://pretalx.com/")))
    assert isinstance(resp, HttpResponseRedirect)
    assert resp["Location"] == "https://pretalx.com/"
