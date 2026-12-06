"""V2-370 (User.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Email người dùng (self.email): Độ dài chuỗi (ε = 1 ký tự), nom = "user@example.com" (16 ký tự), biên = 0 (không thể < 0), 1
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Trạng thái bản ghi mới (self._state.adding): nom = True
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.person.models import user as user_mod
from pretalx.person.models.user import User

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_PARENT_CLEAN_CLS = next(
    c for c in User.__mro__ if "clean" in c.__dict__ and c is not User
)

def _make_user(email, adding):
    obj = object.__new__(User)
    obj._state = SimpleNamespace(adding=adding)
    obj.email = email
    return obj

def _stub_deps(monkeypatch):
    super_clean = MagicMock()
    validate_mock = MagicMock()
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", super_clean)
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)
    return super_clean, validate_mock

def test_V2_370_BB_01_normalizes_email_when_adding(monkeypatch):
    super_clean, validate_mock = _stub_deps(monkeypatch)
    u = _make_user("  Alice@Example.COM  ", adding=True)

    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == "alice@example.com"
    validate_mock.assert_called_once_with("alice@example.com", exclude_user=None)

def test_V2_370_BB_02_normalizes_email_when_existing(monkeypatch):
    super_clean, validate_mock = _stub_deps(monkeypatch)
    u = _make_user("Bob@Test.Org", adding=False)

    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == "bob@test.org"
    validate_mock.assert_called_once_with("bob@test.org", exclude_user=u)

def test_V2_370_BB_03_empty_email_adding(monkeypatch):
    super_clean, validate_mock = _stub_deps(monkeypatch)
    u = _make_user("", adding=True)

    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == ""
    validate_mock.assert_called_once_with("", exclude_user=None)

def test_V2_370_BB_04_none_email_existing(monkeypatch):
    super_clean, validate_mock = _stub_deps(monkeypatch)
    u = _make_user(None, adding=False)

    u.clean()

    super_clean.assert_called_once_with()
    assert u.email is None
    validate_mock.assert_called_once_with(None, exclude_user=u)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_user_bva(email, adding=True):
    obj = object.__new__(User)
    obj._state = SimpleNamespace(adding=adding)
    obj.email = email
    return obj

def test_V2_370_BB_05_boundary_email_len_0(monkeypatch):
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", MagicMock())
    validate_mock = MagicMock()
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)
    u = _make_user_bva("", adding=True)

    u.clean()

    assert u.email == ""
    validate_mock.assert_called_once_with("", exclude_user=None)

def test_V2_370_BB_06_near_boundary_email_len_1(monkeypatch):
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", MagicMock())
    validate_mock = MagicMock()
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)
    u = _make_user_bva("A", adding=True)

    u.clean()

    assert u.email == "a"
    validate_mock.assert_called_once_with("a", exclude_user=None)
