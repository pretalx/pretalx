"""V2-365 (UserForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.person.interfaces.forms import auth as auth_mod

from pretalx.person.interfaces.forms.auth import UserForm

def test_V2_365_BB_01_existing_user_id_returns_directly(monkeypatch):
    mock_create = MagicMock()
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(cleaned_data={"user_id": 42})
    result = UserForm.save(form)

    assert result == 42
    mock_create.assert_not_called()

def test_V2_365_BB_02_missing_user_id_creates_user(monkeypatch):
    created_user = SimpleNamespace(pk=99)
    mock_create = MagicMock(return_value=created_user)
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(
        cleaned_data={
            "register_email": "a@example.com",
            "register_name": "Alice",
            "register_password": "secret",
        }
    )
    result = UserForm.save(form)

    assert result == 99
    assert form.cleaned_data["user_id"] == 99
    mock_create.assert_called_once_with(
        email="a@example.com",
        name="Alice",
        password="secret",
    )

def test_V2_365_BB_03_none_user_id_creates_user(monkeypatch):
    created_user = SimpleNamespace(pk=7)
    mock_create = MagicMock(return_value=created_user)
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(
        cleaned_data={
            "user_id": None,
            "register_email": "b@example.com",
            "register_name": "Bob",
            "register_password": "pw",
        }
    )
    result = UserForm.save(form)

    assert result == 7
    assert form.cleaned_data["user_id"] == 7
    mock_create.assert_called_once_with(
        email="b@example.com",
        name="Bob",
        password="pw",
    )

def test_V2_365_BB_04_missing_register_fields_raises_key_error(monkeypatch):
    monkeypatch.setattr(auth_mod, "create_user", MagicMock())
    form = SimpleNamespace(cleaned_data={"register_email": "c@example.com"})

    with pytest.raises(KeyError):
        UserForm.save(form)
