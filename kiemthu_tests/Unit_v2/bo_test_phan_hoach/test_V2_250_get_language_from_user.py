"""V2-250 (get_language_from_user) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.user.is_authenticated`, `request.user.locale` (khi `is_authenticated=True`), `supported` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-250 (get_language_from_user) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.middleware.locale import get_language_from_user

pytestmark = pytest.mark.unit


def test_v2_250_bb_01_authenticated_supported_locale():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="en")
    )
    assert get_language_from_user(request, ["en", "de"]) == "en"


def test_v2_250_bb_02_authenticated_unsupported_locale():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="fr")
    )
    assert get_language_from_user(request, ["en", "de"]) is None


def test_v2_250_bb_03_authenticated_empty_supported():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="en")
    )
    assert get_language_from_user(request, []) is None


def test_v2_250_bb_04_unauthenticated_returns_none():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=False, locale="en")
    )
    assert get_language_from_user(request, ["en", "de"]) is None
