"""V2-370 (User.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.email` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models import user as user_mod
from pretalx.person.models.user import User

_PARENT_CLEAN_CLS = next(
    c for c in User.__mro__ if "clean" in c.__dict__ and c is not User
)


def _make_user(email, adding=True):
    obj = object.__new__(User)
    obj._state = SimpleNamespace(adding=adding)
    obj.email = email
    return obj


def test_V2_370_BB_05_boundary_email_len_0(monkeypatch):
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", MagicMock())
    validate_mock = MagicMock()
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)
    u = _make_user("", adding=True)

    u.clean()

    assert u.email == ""
    validate_mock.assert_called_once_with("", exclude_user=None)


def test_V2_370_BB_06_near_boundary_email_len_1(monkeypatch):
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", MagicMock())
    validate_mock = MagicMock()
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)
    u = _make_user("A", adding=True)

    u.clean()

    assert u.email == "a"
    validate_mock.assert_called_once_with("a", exclude_user=None)
