"""V2-135 (get_api_version_from_request) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.headers.get("pretalx-version")`, `request.auth` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.versions import CURRENT_VERSION, get_api_version_from_request


def test_V2_135_BB_01_valid_header_no_auth():
    req = SimpleNamespace(headers={"pretalx-version": "v1"}, auth=None)
    assert get_api_version_from_request(req) == "v1"


def test_V2_135_BB_02_no_header_valid_auth_version():
    auth = SimpleNamespace(version="v1", save=MagicMock())
    req = SimpleNamespace(headers={}, auth=auth)
    assert get_api_version_from_request(req) == "v1"
    auth.save.assert_not_called()


def test_V2_135_BB_03_no_header_no_auth_defaults_current():
    req = SimpleNamespace(headers={}, auth=None)
    assert get_api_version_from_request(req) == CURRENT_VERSION


def test_V2_135_BB_04_no_header_auth_without_version_saves():
    auth = SimpleNamespace(version=None, save=MagicMock())
    req = SimpleNamespace(headers={}, auth=auth)
    assert get_api_version_from_request(req) == CURRENT_VERSION
    assert auth.version == CURRENT_VERSION
    auth.save.assert_called_once_with(update_fields=["version"])


def test_V2_135_BB_05_header_overrides_auth_version():
    auth = SimpleNamespace(version="v1", save=MagicMock())
    req = SimpleNamespace(headers={"pretalx-version": "v-next"}, auth=auth)
    assert get_api_version_from_request(req) == "v-next"
    assert auth.version == "v1"
    auth.save.assert_not_called()


def test_V2_135_BB_06_removed_legacy_version_raises():
    req = SimpleNamespace(headers={"pretalx-version": "LEGACY"}, auth=None)
    with pytest.raises(exceptions.APIException, match="API version LEGACY has been removed"):
        get_api_version_from_request(req)


def test_V2_135_BB_07_unsupported_auth_version_raises():
    auth = SimpleNamespace(version="v99", save=MagicMock())
    req = SimpleNamespace(headers={}, auth=auth)
    with pytest.raises(exceptions.APIException, match="Unsupported version: v99"):
        get_api_version_from_request(req)
    auth.save.assert_not_called()
