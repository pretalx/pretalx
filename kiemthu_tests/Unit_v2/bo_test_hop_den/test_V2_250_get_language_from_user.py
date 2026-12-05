"""V2-250 (get_language_from_user) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_authenticated, request.user.locale (khi is_authenticated=True), supported
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
