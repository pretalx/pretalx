"""V2-326 (RecoverView.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.kwargs.get('token'), form.cleaned_data['password']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.common.text.phrases import phrases

from pretalx.orga.views import auth as auth_module

from pretalx.orga.views.auth import RecoverView

def test_v2_326_bb_01_valid_token_resets_password(monkeypatch):
    change_pw = MagicMock(return_value=True)
    msg_success = MagicMock()
    parent_resp = object()
    parent_form_valid = MagicMock(return_value=parent_resp)

    monkeypatch.setattr(auth_module, "change_password_after_reset", change_pw)
    monkeypatch.setattr(auth_module.messages, "success", msg_success)
    monkeypatch.setattr(RecoverView.__mro__[1], "form_valid", parent_form_valid)

    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "valid-tok"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock()
    form = SimpleNamespace(cleaned_data={"password": "NewPass123"})

    result = view.form_valid(form)

    assert result is parent_resp
    change_pw.assert_called_once_with("valid-tok", "NewPass123")
    msg_success.assert_called_once_with(view.request, phrases.cfp.auth_reset_success)
    parent_form_valid.assert_called_once_with(form)
    view.token_invalid.assert_not_called()

def test_v2_326_bb_02_invalid_token_returns_token_invalid(monkeypatch):
    change_pw = MagicMock(return_value=False)
    msg_success = MagicMock()
    parent_form_valid = MagicMock()

    monkeypatch.setattr(auth_module, "change_password_after_reset", change_pw)
    monkeypatch.setattr(auth_module.messages, "success", msg_success)
    monkeypatch.setattr(RecoverView.__mro__[1], "form_valid", parent_form_valid)

    invalid_resp = object()
    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "bad-tok"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock(return_value=invalid_resp)
    form = SimpleNamespace(cleaned_data={"password": "NewPass123"})

    result = view.form_valid(form)

    assert result is invalid_resp
    change_pw.assert_called_once_with("bad-tok", "NewPass123")
    view.token_invalid.assert_called_once_with()
    msg_success.assert_not_called()
    parent_form_valid.assert_not_called()

def test_v2_326_bb_03_missing_token_passes_none(monkeypatch):
    change_pw = MagicMock(return_value=False)
    monkeypatch.setattr(auth_module, "change_password_after_reset", change_pw)

    invalid_resp = object()
    view = RecoverView.__new__(RecoverView)
    view.kwargs = {}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock(return_value=invalid_resp)
    form = SimpleNamespace(cleaned_data={"password": "NewPass123"})

    result = view.form_valid(form)

    assert result is invalid_resp
    change_pw.assert_called_once_with(None, "NewPass123")
