"""V2-054 (SessionMiddleware.process_response) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: response.status_code (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U072 (SessionMiddleware.process_response) — Bộ test Biên & Cận biên


from unittest.mock import MagicMock


import pytest


from django.conf import settings


from django.contrib.sessions.backends.base import UpdateError


from django.http import HttpResponse


from django.test import RequestFactory, override_settings


from pretalx.common.middleware.domains import SessionMiddleware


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


@pytest.mark.parametrize('status_code, should_save', [(500, False), (499, True), (501, True)], ids=['U072-BB-08', 'U072-BB-09', 'U072-BB-10'])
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
