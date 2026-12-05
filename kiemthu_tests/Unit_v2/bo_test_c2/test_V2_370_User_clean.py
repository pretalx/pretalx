from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models import user as user_mod
from pretalx.person.models.user import User

_PARENT_CLEAN_CLS = next(
    c for c in User.__mro__ if "clean" in c.__dict__ and c is not User
)


def _make_user(email, adding):
    obj = object.__new__(User)
    obj._state = SimpleNamespace(adding=adding)
    obj.email = email
    return obj


def test_V2_370_C2_branch_L173_true_email_truthy(monkeypatch):
    """Phủ nhánh L173→L174 (Đúng): self.email có giá trị."""
    super_clean = MagicMock()
    validate_mock = MagicMock()
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", super_clean)
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)

    u = _make_user("  USER@EXAMPLE.COM ", adding=False)
    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == "user@example.com"
    validate_mock.assert_called_once_with("user@example.com", exclude_user=u)


def test_V2_370_C2_branch_L173_false_email_falsy(monkeypatch):
    """Phủ nhánh L173→L175 (Sai): self.email rỗng hoặc None."""
    super_clean = MagicMock()
    validate_mock = MagicMock()
    monkeypatch.setattr(_PARENT_CLEAN_CLS, "clean", super_clean)
    monkeypatch.setattr(user_mod, "validate_email_unique", validate_mock)

    u = _make_user("", adding=True)
    u.clean()

    super_clean.assert_called_once_with()
    assert u.email == ""
    validate_mock.assert_called_once_with("", exclude_user=None)
