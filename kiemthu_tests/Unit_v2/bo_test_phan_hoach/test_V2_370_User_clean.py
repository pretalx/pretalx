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
