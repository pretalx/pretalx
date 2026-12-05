from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models.user import User

_PARENT_DELETE_CLS = next(
    c for c in User.__mro__ if "delete_files" in c.__dict__ and c is not User
)


def _setup_user(monkeypatch, pictures):
    super_mock = MagicMock(return_value="ok")
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    return object.__new__(User), super_mock


def test_V2_371_C2_loop_0_iterations(monkeypatch):
    """Phủ nhánh L263→L265 (thoát vòng lặp ngay): 0 ảnh."""
    u, super_mock = _setup_user(monkeypatch, [])
    assert u.delete_files() == "ok"
    super_mock.assert_called_once_with()


def test_V2_371_C2_loop_1_iteration(monkeypatch):
    """Phủ nhánh L263→L264 (lặp 1 lần) rồi L263→L265."""
    pic = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user(monkeypatch, [pic])
    assert u.delete_files() == "ok"
    pic.delete.assert_called_once_with()
    super_mock.assert_called_once_with()


def test_V2_371_C2_loop_2_iterations(monkeypatch):
    """Phủ nhánh L263→L264 lặp nhiều lần (2 ảnh) rồi thoát vòng lặp."""
    pics = [SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())]
    u, super_mock = _setup_user(monkeypatch, pics)
    assert u.delete_files() == "ok"
    for p in pics:
        p.delete.assert_called_once_with()
    super_mock.assert_called_once_with()
