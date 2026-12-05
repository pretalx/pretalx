"""V2-166 (redirect_view) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.GET['url'] (chữ ký), scheme của URL sau giải ký, request.headers['referer']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.core import signing

from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect

from django.test import RequestFactory

from pretalx.common.views import redirect as redirect_mod

from pretalx.common.views.redirect import redirect_view

pytestmark = pytest.mark.unit

def _sign(url):
    return signing.Signer(salt="safe-redirect").sign(url)

def test_V2_166_BB_01():
    rf = RequestFactory()
    req = rf.get("/redirect/", {"url": "tampered"})
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Invalid parameter"

def test_V2_166_BB_02():
    rf = RequestFactory()
    req = rf.get("/redirect/", {"url": _sign("javascript:alert(1)")})
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Invalid parameter"

def test_V2_166_BB_03():
    rf = RequestFactory()
    req = rf.get(
        "/redirect/",
        {"url": _sign("https://example.com/path")},
        HTTP_REFERER="http://testserver/page",
    )
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseRedirect)
    assert resp.status_code == 302
    assert resp["Location"] == "https://example.com/path"

def test_V2_166_BB_04(monkeypatch):
    captured = {}

    def fake_render(request, template, context):
        captured["template"] = template
        captured["context"] = context
        return HttpResponse("rendered")

    monkeypatch.setattr(redirect_mod, "render", fake_render)
    rf = RequestFactory()
    req = rf.get("/redirect/", {"url": _sign("https://example.com/path")})
    resp = redirect_view(req)
    assert resp.status_code == 200
    assert captured["template"] == "common/redirect.html"
    assert captured["context"]["hostname"] == "example.com"
    assert str(captured["context"]["host"]) == "<strong>example.com</strong>"
    assert captured["context"]["url"] == "https://example.com/path"

def test_V2_166_BB_05():
    rf = RequestFactory()
    req = rf.get(
        "/redirect/",
        {"url": _sign("/relative/path")},
        HTTP_REFERER="http://testserver/page",
    )
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseRedirect)
    assert resp["Location"] == "/relative/path"

def test_V2_166_BB_06(monkeypatch):
    captured = {}

    def fake_render(request, template, context):
        captured["template"] = template
        captured["context"] = context
        return HttpResponse("rendered")

    monkeypatch.setattr(redirect_mod, "render", fake_render)
    rf = RequestFactory()
    req = rf.get(
        "/redirect/",
        {"url": _sign("HTTPS://example.org")},
        HTTP_REFERER="https://evil.com/",
    )
    resp = redirect_view(req)
    assert resp.status_code == 200
    assert captured["template"] == "common/redirect.html"
    assert captured["context"]["hostname"] == "example.org"
    assert captured["context"]["url"] == "HTTPS://example.org"
