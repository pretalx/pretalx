# V2-360 (create_user) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.person.domain import user as user_domain
from pretalx.person.domain.user import create_user


pytestmark = pytest.mark.unit


class _StubUser:
    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.events = []

    def set_unusable_password(self):
        self.events.append("unusable")

    def set_password(self, pw):
        self.events.append(("pw", pw))

    def clean(self):
        self.events.append("clean")

    def save(self):
        self.events.append("save")


def test_V2_360_c2_password_is_none(monkeypatch):
    """Phủ nhánh L40->L41 (Đúng): password is None."""
    monkeypatch.setattr(user_domain, "User", _StubUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    res = create_user(email="u1@example.com", name=" Bob ", password=None)
    assert res.kwargs["name"] == "Bob"
    assert res.events == ["unusable", "clean", "save"]


def test_V2_360_c2_password_provided(monkeypatch):
    """Phủ nhánh L40->L43 (Sai): password is not None."""
    monkeypatch.setattr(user_domain, "User", _StubUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    res = create_user(email="u2@example.com", password="pw!")
    assert res.kwargs["name"] == ""
    assert res.events == [("pw", "pw!"), "clean", "save"]
