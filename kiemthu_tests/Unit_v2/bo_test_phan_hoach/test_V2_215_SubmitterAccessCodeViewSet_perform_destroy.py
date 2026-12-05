"""V2-215 (SubmitterAccessCodeViewSet.perform_destroy) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `instance` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-215 (SubmitterAccessCodeViewSet.perform_destroy) — Bộ test Phân hoạch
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
