"""V2-054 (SessionMiddleware.process_response) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): response.status_code
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.session, cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng, session.accessed, session.modified / SESSION_SAVE_EVERY_REQUEST, get_expire_at_browser_close(), session.save(), request.scheme, request.host (cookie domain)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock
import pytest
from django.conf import settings
from django.contrib.sessions.backends.base import UpdateError
from django.http import HttpResponse
from django.test import RequestFactory, override_settings
from pretalx.common.middleware.domains import SessionMiddleware

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()

def _make_session(
    *,
    empty=False,
    accessed=True,
    modified=True,
    expire_at_browser_close=False,
    expiry_age=1209600,
    session_key="sess123",
):
    session = MagicMock()
    session.accessed = accessed
    session.modified = modified
    session.is_empty.return_value = empty
    session.get_expire_at_browser_close.return_value = expire_at_browser_close
    session.get_expiry_age.return_value = expiry_age
    session.session_key = session_key
    return session

@override_settings(
    SITE_NETLOC="pretalx.example.com",
    SESSION_COOKIE_NAME="pretalx_session",
    SESSION_COOKIE_DOMAIN=".example.com",
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_SAVE_EVERY_REQUEST=False,
)
def test_V2_054_BB_01():
    request = _rf.get("/", secure=True)
    request.host = "pretalx.example.com"
    request.session = _make_session()
    mw = SessionMiddleware(lambda r: HttpResponse())
    response = mw.process_response(request, HttpResponse(status=200))
    assert "Cookie" in response.get("Vary", "")
    request.session.save.assert_called_once()
    cookie = response.cookies["pretalx_session"]
    assert cookie.value == "sess123"
    assert cookie["max-age"] == 1209600
    assert cookie["expires"]
    assert cookie["secure"] is True
    assert cookie["domain"] == ".example.com"
    assert cookie["samesite"] == "Lax"

@override_settings(SESSION_COOKIE_NAME="pretalx_session", SESSION_SAVE_EVERY_REQUEST=False)
def test_V2_054_BB_02():
    request = _rf.get("/")
    request.host = "pretalx.example.com"
    request.session = _make_session(empty=True, accessed=False, modified=False)
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    assert "pretalx_session" not in response.cookies
    assert "Vary" not in response
    request.session.save.assert_not_called()

@override_settings(
    SITE_NETLOC="pretalx.example.com",
    SESSION_COOKIE_NAME="pretalx_session",
    SESSION_COOKIE_DOMAIN=".example.com",
    SESSION_SAVE_EVERY_REQUEST=True,
)
def test_V2_054_BB_03():
    request = _rf.get("/")
    request.host = "localhost"
    session = _make_session(
        empty=False, accessed=False, modified=False, expire_at_browser_close=True
    )
    session.save.side_effect = UpdateError()
    session.create.side_effect = lambda: setattr(session, "session_key", "new_sess")
    request.session = session
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    assert "Vary" not in response
    session.create.assert_called_once()
    cookie = response.cookies["pretalx_session"]
    assert cookie.value == "new_sess"
    assert cookie["max-age"] == ""
    assert cookie["expires"] == ""
    assert cookie["secure"] == ""
    assert cookie["domain"] == ""

@override_settings(SESSION_COOKIE_NAME="pretalx_session")
def test_V2_054_BB_04():
    request = _rf.get("/")
    request.COOKIES["pretalx_session"] = "abc"
    request.session = _make_session(empty=True, accessed=True, modified=True)
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    cookie = response.cookies["pretalx_session"]
    assert cookie["max-age"] == 0
    assert "1970" in cookie["expires"]
    assert "Vary" not in response
    request.session.save.assert_not_called()

@override_settings(
    SITE_NETLOC="pretalx.example.com",
    SESSION_COOKIE_NAME="pretalx_session",
    SESSION_COOKIE_DOMAIN=".example.com",
)
def test_V2_054_BB_05():
    request = _rf.get("/", secure=True)
    request.host = "talks.custom.org"
    request.session = _make_session()
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    request.session.save.assert_called_once()
    cookie = response.cookies["pretalx_session"]
    assert cookie["secure"] is True
    assert cookie["domain"] == ""

@override_settings(SESSION_COOKIE_NAME="pretalx_session")
def test_V2_054_BB_06():
    request = _rf.get("/")
    request.host = "pretalx.example.com"
    request.session = _make_session()
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=500)
    )
    assert "Cookie" in response.get("Vary", "")
    request.session.save.assert_not_called()
    assert "pretalx_session" not in response.cookies

def test_V2_054_BB_07():
    request = _rf.get("/")
    orig = HttpResponse(status=200)
    response = SessionMiddleware(lambda r: orig).process_response(request, orig)
    assert response is orig
    assert not response.cookies
    assert "Vary" not in response

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('status_code, should_save', [(500, False), (499, True), (501, True)], ids=['V2-054-BB-08', 'V2-054-BB-09', 'V2-054-BB-10'])
@override_settings(SESSION_COOKIE_NAME="pretalx_session", SITE_NETLOC="pretalx.example.com")
def test_process_response_status_boundaries(status_code, should_save):
    request = _rf.get("/")
    request.host = "pretalx.example.com"
    request.session = _make_session(accessed=True, modified=True)
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=status_code)
    )
    if should_save:
        request.session.save.assert_called_once()
        assert settings.SESSION_COOKIE_NAME in response.cookies
    else:
        request.session.save.assert_not_called()
        assert settings.SESSION_COOKIE_NAME not in response.cookies
