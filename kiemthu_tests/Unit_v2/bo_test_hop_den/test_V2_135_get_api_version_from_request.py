"""V2-135 (get_api_version_from_request) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.headers.get('pretalx-version'), request.auth
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
