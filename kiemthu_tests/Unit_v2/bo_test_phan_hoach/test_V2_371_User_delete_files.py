"""V2-371 (User.delete_files) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.pictures.all()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models.user import User

_PARENT_DELETE_CLS = next(
    c for c in User.__mro__ if "delete_files" in c.__dict__ and c is not User
)


def _setup_user(monkeypatch, pictures, super_return="done"):
    super_mock = MagicMock(return_value=super_return)
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    u = object.__new__(User)
    return u, super_mock


def test_V2_371_BB_01_no_pictures_calls_super_only(monkeypatch):
    u, super_mock = _setup_user(monkeypatch, [], super_return="done")

    result = u.delete_files()

    assert result == "done"
    super_mock.assert_called_once_with()


def test_V2_371_BB_02_multiple_pictures_deletes_all_and_calls_super(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    pic2 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user(monkeypatch, [pic1, pic2], super_return="done")

    result = u.delete_files()

    pic1.delete.assert_called_once_with()
    pic2.delete.assert_called_once_with()
    assert result == "done"
    super_mock.assert_called_once_with()
