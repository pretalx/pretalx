"""V2-273 (CRUDView.form_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, request (POST, FILES)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
