"""V2-123 (UserForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data (super().clean()), self._is_rate_limited()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from django import forms

from django.core.exceptions import ValidationError

from pretalx.person.interfaces.forms.auth import UserForm

pytestmark = pytest.mark.unit

def _make_form(monkeypatch, cleaned_data, rate_limited=False):
    monkeypatch.setattr(forms.Form, "clean", lambda self: dict(cleaned_data))
    form = UserForm()
    form._is_rate_limited = MagicMock(return_value=rate_limited)
    form._clean_login = MagicMock(side_effect=lambda d: {**d, "mode": "login"})
    form._clean_register = MagicMock(side_effect=lambda d: {**d, "mode": "register"})
    return form

def test_V2_123_BB_01(monkeypatch):
    data = {"login_email": "a@b.c", "login_password": "pw"}
    form = _make_form(monkeypatch, data, rate_limited=False)
    result = form.clean()
    assert result["mode"] == "login"
    assert form.is_registration is False
    form._clean_login.assert_called_once_with(data)
    form._clean_register.assert_not_called()

def test_V2_123_BB_02(monkeypatch):
    data = {
        "register_email": "a@b.c",
        "register_password": "pw",
        "register_name": "Alice",
    }
    form = _make_form(monkeypatch, data, rate_limited=False)
    result = form.clean()
    assert result["mode"] == "register"
    assert form.is_registration is True
    form._clean_register.assert_called_once_with(data)
    form._clean_login.assert_not_called()

def test_V2_123_BB_03(monkeypatch):
    data = {
        "login_email": "a@b.c",
        "login_password": "pw",
        "register_email": "r@b.c",
        "register_password": "rpw",
        "register_name": "Bob",
    }
    form = _make_form(monkeypatch, data, rate_limited=False)
    result = form.clean()
    assert result["mode"] == "login"
    assert form.is_registration is False
    form._clean_login.assert_called_once_with(data)
    form._clean_register.assert_not_called()

def test_V2_123_BB_04(monkeypatch):
    data = {"login_email": "a@b.c", "register_email": "a@b.c"}
    form = _make_form(monkeypatch, data, rate_limited=False)
    with pytest.raises(ValidationError) as exc:
        form.clean()
    assert str(form.FIELDS_ERROR) in str(exc.value)
    form._is_rate_limited.assert_not_called()

def test_V2_123_BB_05(monkeypatch):
    data = {"login_email": "a@b.c", "login_password": "pw"}
    form = _make_form(monkeypatch, data, rate_limited=True)
    with pytest.raises(ValidationError) as exc:
        form.clean()
    assert exc.value.code == "rate_limit"
    form._clean_login.assert_not_called()
    form._clean_register.assert_not_called()
