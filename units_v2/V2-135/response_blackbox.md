# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-135` (`get_api_version_from_request`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/versions.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_135_get_api_version_from_request.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.headers.get('pretalx-version') | P1: phiên bản hợp lệ ('v1', 'v2', 'v-next'); P2: vắng/rỗng (None/'' → fallback) | P3: phiên bản đã gỡ ('LEGACY') hoặc không hỗ trợ ('v99') → APIException |
| Request.auth | P1: None; P2: có auth với version=''/None (tự động lưu version); P3: có auth với version hợp lệ đã đặt sẵn (không lưu lại) | P4: có auth với version không hỗ trợ (khi không có header) → APIException |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-135-BB-01` | Phân hoạch | header: P1 ('v1'); auth: P1 (None) | headers={'pretalx-version': 'v1'}, auth=None | get_api_version_from_request(request) | Trả về 'v1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-02` | Phân hoạch | header: P2 (None); auth: P3 (version='v1') | headers={}, auth.version='v1' | get_api_version_from_request(request) | Trả về 'v1', KHÔNG gọi auth.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-03` | Phân hoạch | header: P2 (None); auth: P1 (None) | headers={}, auth=None | get_api_version_from_request(request) | Trả về CURRENT_VERSION ('v2') | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-04` | Phân hoạch | header: P2 (None); auth: P2 (version=None) | headers={}, auth.version=None | get_api_version_from_request(request) | Trả về 'v2', gán auth.version='v2', gọi auth.save(update_fields=['version']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-05` | Phân hoạch | header: P1 ('v-next'); auth: P3 (version='v1') | headers={'pretalx-version': 'v-next'}, auth.version='v1' | get_api_version_from_request(request) | Ưu tiên header, trả về 'v-next', KHÔNG gọi auth.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-135-BB-06` | Phân hoạch | header: P3 ('LEGACY' | Invalid); auth: P1 | headers={'pretalx-version': 'LEGACY'}, auth=None | get_api_version_from_request(request) | Ném APIException chứa thông báo 'API version LEGACY has been removed' | **Đúng như kết quả mong đợi** |
| `V2-135-BB-07` | Phân hoạch | header: P2; auth: P4 (version='v99' | Invalid) | headers={}, auth.version='v99' | get_api_version_from_request(request) | Ném APIException chứa 'Unsupported version: v99' | **Đúng như kết quả mong đợi** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_135_get_api_version_from_request.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_135_get_api_version_from_request.py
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
```
