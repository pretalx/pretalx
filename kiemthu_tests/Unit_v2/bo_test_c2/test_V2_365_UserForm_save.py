from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.interfaces.forms import auth as auth_mod
from pretalx.person.interfaces.forms.auth import UserForm


def test_V2_365_C2_branch_L423_true_returns_existing_user_id(monkeypatch):
    """Phủ nhánh L423→L424 (Đúng): cleaned_data đã có user_id."""
    mock_create = MagicMock()
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(cleaned_data={"user_id": 10})
    assert UserForm.save(form) == 10
    mock_create.assert_not_called()


def test_V2_365_C2_branch_L423_false_creates_and_stores_user_id(monkeypatch):
    """Phủ nhánh L423→L426 (Sai): chưa có user_id, gọi create_user và lưu pk."""
    mock_create = MagicMock(return_value=SimpleNamespace(pk=55))
    monkeypatch.setattr(auth_mod, "create_user", mock_create)

    form = SimpleNamespace(
        cleaned_data={
            "register_email": "new@example.com",
            "register_name": "New User",
            "register_password": "password123",
        }
    )
    assert UserForm.save(form) == 55
    assert form.cleaned_data["user_id"] == 55
    mock_create.assert_called_once_with(
        email="new@example.com",
        name="New User",
        password="password123",
    )
