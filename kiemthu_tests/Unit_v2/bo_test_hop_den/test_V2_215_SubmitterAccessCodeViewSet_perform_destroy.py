"""V2-215 (SubmitterAccessCodeViewSet.perform_destroy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from rest_framework import exceptions

from pretalx.api.views import access_code as access_code_module

from pretalx.api.views.access_code import SubmitterAccessCodeViewSet

from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit

def test_V2_215_BB_01(monkeypatch):
    super_destroy = MagicMock()
    monkeypatch.setattr(access_code_module, "can_delete_access_code", lambda inst: True)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    code_obj = SimpleNamespace(code="FREE2026")

    result = view.perform_destroy(code_obj)

    assert result is None
    super_destroy.assert_called_once_with(code_obj)

def test_V2_215_BB_02(monkeypatch):
    super_destroy = MagicMock()
    monkeypatch.setattr(
        access_code_module, "can_delete_access_code", lambda inst: False
    )
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    code_obj = SimpleNamespace(code="USED2026")

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an access code that has been used already.",
    ):
        view.perform_destroy(code_obj)

    super_destroy.assert_not_called()
