"""V2-371 (User.delete_files) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách ảnh của người dùng (self.pictures.all()): Số lượng phần tử (ε = 1), nom = 3 ảnh, biên = 0 (không thể < 0), 1, 2
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.person.models.user import User

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_user_bva(monkeypatch, pictures):
    super_mock = MagicMock(return_value=True)
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    return object.__new__(User), super_mock

def test_V2_371_BB_03_boundary_0_pictures(monkeypatch):
    u, super_mock = _setup_user_bva(monkeypatch, [])
    assert u.delete_files() is True
    super_mock.assert_called_once_with()

def test_V2_371_BB_04_near_boundary_1_picture(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user_bva(monkeypatch, [pic1])
    assert u.delete_files() is True
    pic1.delete.assert_called_once_with()
    super_mock.assert_called_once_with()

def test_V2_371_BB_05_near_boundary_2_pictures(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    pic2 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user_bva(monkeypatch, [pic1, pic2])
    assert u.delete_files() is True
    pic1.delete.assert_called_once_with()
    pic2.delete.assert_called_once_with()
    super_mock.assert_called_once_with()
