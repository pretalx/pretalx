"""V2-209 (api_exception_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): exc, context
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json

from unittest.mock import MagicMock

import pytest

from rest_framework import exceptions

from pretalx.api import exceptions as api_exceptions

from pretalx.api.exceptions import api_exception_handler

pytestmark = pytest.mark.unit

def test_V2_209_BB_01(monkeypatch):
    debug_mock = MagicMock()
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)
    exc = exceptions.PermissionDenied("Forbidden")

    response = api_exception_handler(exc, {})

    assert response is not None
    assert response.status_code == 403
    debug_mock.assert_called_once_with(
        "API Exception [%s]: %s", 403, json.dumps(exc.detail)
    )

def test_V2_209_BB_02(monkeypatch):
    debug_mock = MagicMock()
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)
    exc = exceptions.ValidationError({"name": ["Required"]})

    response = api_exception_handler(exc, {"view": None})

    assert response is not None
    assert response.status_code == 400
    debug_mock.assert_called_once_with(
        "API Exception [%s]: %s", 400, json.dumps(exc.detail)
    )

def test_V2_209_BB_03(monkeypatch):
    debug_mock = MagicMock()
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)

    response = api_exception_handler(ValueError("boom"), {})

    assert response is None
    debug_mock.assert_not_called()
