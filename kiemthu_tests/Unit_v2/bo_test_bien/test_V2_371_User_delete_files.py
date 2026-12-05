"""V2-371 (User.delete_files) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.pictures.all()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models.user import User

_PARENT_DELETE_CLS = next(
    c for c in User.__mro__ if "delete_files" in c.__dict__ and c is not User
)


def _setup_user(monkeypatch, pictures):
    super_mock = MagicMock(return_value=True)
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    return object.__new__(User), super_mock


def test_V2_371_BB_03_boundary_0_pictures(monkeypatch):
    u, super_mock = _setup_user(monkeypatch, [])
    assert u.delete_files() is True
    super_mock.assert_called_once_with()


def test_V2_371_BB_04_near_boundary_1_picture(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user(monkeypatch, [pic1])
    assert u.delete_files() is True
    pic1.delete.assert_called_once_with()
    super_mock.assert_called_once_with()


def test_V2_371_BB_05_near_boundary_2_pictures(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    pic2 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user(monkeypatch, [pic1, pic2])
    assert u.delete_files() is True
    pic1.delete.assert_called_once_with()
    pic2.delete.assert_called_once_with()
    super_mock.assert_called_once_with()
