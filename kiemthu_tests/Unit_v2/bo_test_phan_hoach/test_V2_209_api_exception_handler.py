"""V2-209 (api_exception_handler) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `exc`, `context` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-209 (api_exception_handler) — Bộ test Phân hoạch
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
