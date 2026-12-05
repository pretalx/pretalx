"""V2-360 (create_user) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `name`, `password`, `**kwargs` (`locale`, `timezone`, khác) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-360 (create_user) — Bộ test Phân hoạch
import pytest
from pretalx.person.domain import user as user_domain
from pretalx.person.domain.user import create_user


pytestmark = pytest.mark.unit


class _FakeUser:
    def __init__(self, **kwargs):
        self.init_kwargs = kwargs
        self.calls = []

    def set_unusable_password(self):
        self.calls.append(("set_unusable_password",))

    def set_password(self, raw):
        self.calls.append(("set_password", raw))

    def clean(self):
        self.calls.append(("clean",))

    def save(self):
        self.calls.append(("save",))


def test_V2_360_BB_01(monkeypatch):
    monkeypatch.setattr(user_domain, "User", _FakeUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    u = create_user(email="a@example.com", name=None)

    assert isinstance(u, _FakeUser)
    assert u.init_kwargs == {
        "email": "a@example.com",
        "name": "",
        "locale": "en",
        "timezone": "UTC",
    }
    assert u.calls == [("set_unusable_password",), ("clean",), ("save",)]


def test_V2_360_BB_02(monkeypatch):
    monkeypatch.setattr(user_domain, "User", _FakeUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "en")
    monkeypatch.setattr(user_domain.timezone, "get_current_timezone_name", lambda: "UTC")

    u = create_user(
        email="b@example.com",
        name="  Alice  ",
        password="secret",
        locale="de",
        timezone="Europe/Berlin",
        is_active=False,
    )

    assert u.init_kwargs == {
        "email": "b@example.com",
        "name": "Alice",
        "locale": "de",
        "timezone": "Europe/Berlin",
        "is_active": False,
    }
    assert u.calls == [("set_password", "secret"), ("clean",), ("save",)]


def test_V2_360_BB_03(monkeypatch):
    monkeypatch.setattr(user_domain, "User", _FakeUser)
    monkeypatch.setattr(user_domain, "get_language", lambda: "vi")
    monkeypatch.setattr(
        user_domain.timezone, "get_current_timezone_name", lambda: "Asia/Ho_Chi_Minh"
    )

    u = create_user(email="c@example.com", name="   ", password="")

    assert u.init_kwargs["name"] == ""
    assert u.init_kwargs["locale"] == "vi"
    assert u.init_kwargs["timezone"] == "Asia/Ho_Chi_Minh"
    assert u.calls == [("set_password", ""), ("clean",), ("save",)]
