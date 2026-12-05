"""V2-273 (CRUDView.form_handler) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.object, request (POST, FILES) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-273 (CRUDView.form_handler) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db import transaction

from pretalx.common.views.generic import CRUDView


def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: False)


def test_V2_273_BB_01_valid_form_create_calls_form_valid(monkeypatch):
    _stub_atomic(monkeypatch)
    form = MagicMock()
    form.is_valid.return_value = True
    valid_resp = SimpleNamespace(status="valid")

    view = SimpleNamespace(
        object=None,
        get_form=MagicMock(return_value=form),
        form_valid=MagicMock(return_value=valid_resp),
        form_invalid=MagicMock(),
    )
    request = SimpleNamespace(POST={"name": "Talk"}, FILES={"file": "f"})

    result = CRUDView.form_handler(view, request)
    assert result is valid_resp
    view.get_form.assert_called_once_with(
        instance=None, data=request.POST, files=request.FILES
    )
    view.form_valid.assert_called_once_with(form)
    view.form_invalid.assert_not_called()


def test_V2_273_BB_02_invalid_form_update_calls_form_invalid(monkeypatch):
    _stub_atomic(monkeypatch)
    form = MagicMock()
    form.is_valid.return_value = False
    invalid_resp = SimpleNamespace(status="invalid")
    existing_obj = SimpleNamespace(pk=7)

    view = SimpleNamespace(
        object=existing_obj,
        get_form=MagicMock(return_value=form),
        form_valid=MagicMock(),
        form_invalid=MagicMock(return_value=invalid_resp),
    )
    request = SimpleNamespace(POST={"name": ""}, FILES={})

    result = CRUDView.form_handler(view, request)
    assert result is invalid_resp
    view.get_form.assert_called_once_with(
        instance=existing_obj, data=request.POST, files=request.FILES
    )
    view.form_invalid.assert_called_once_with(form)
    view.form_valid.assert_not_called()
