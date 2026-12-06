# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-298` (`validate_team_has_permission`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/validators/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_298_validate_team_has_permission.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số quyền được bật trong dữ liệu nhóm (data) | Số lượng phần tử (bước nhảy 1) | 3 quyền | 0 (dưới biên hợp lệ, không thể < 0), 1 (biên dưới hợp lệ), 2 (cận biên trên của 1), 5 (cận biên dưới của 6), 6 (biên trên hợp lệ, không thể > 6) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Dữ liệu phân quyền của nhóm (data) | P1: Có ít nhất 1 trong 6 trường quyền mang giá trị đúng (True) | P2: Tất cả 6 trường quyền đều mang giá trị sai (False); P3: Từ điển rỗng hoặc chỉ chứa khóa không thuộc 6 trường quyền |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-298-BB-01` | Phân hoạch | data: P1 | không có | validate_team_has_permission({'is_reviewer': True, 'can_create_events': False}) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-02` | Phân hoạch | data: P2 | không có | validate_team_has_permission({f: False for f in TEAM_PERMISSION_FIELDS}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-03` | Phân hoạch | data: P3 | không có | validate_team_has_permission({'name': 'Reviewers'}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-04` | Biên | số quyền bật = 0 (dưới biên hợp lệ, không thể < 0) | không có | validate_team_has_permission({}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-05` | Biên | số quyền bật = 1 (biên dưới hợp lệ) | không có | validate_team_has_permission({'can_create_events': True}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-06` | Cận biên | số quyền bật = 2 (cận biên trên của 1) | không có | validate_team_has_permission({'can_create_events': True, 'can_change_teams': True}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-07` | Cận biên | số quyền bật = 5 (cận biên dưới của 6) | không có | validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS[:5]}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-08` | Biên | số quyền bật = 6 (biên trên hợp lệ, không thể > 6) | không có | validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_298_validate_team_has_permission.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_298_validate_team_has_permission.py
"""V2-298 (validate_team_has_permission) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators.team import (
    TEAM_PERMISSION_FIELDS,
    validate_team_has_permission,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_298_BB_01_has_at_least_one_permission():
    """V2-298-BB-01: có ít nhất 1 quyền bật -> trả về None."""
    assert (
        validate_team_has_permission({"is_reviewer": True, "can_create_events": False})
        is None
    )

def test_V2_298_BB_02_all_permissions_false():
    """V2-298-BB-02: tất cả 6 quyền đều False -> ValidationError."""
    data = {field: False for field in TEAM_PERMISSION_FIELDS}
    with pytest.raises(ValidationError, match="Please pick at least one permission"):
        validate_team_has_permission(data)

def test_V2_298_BB_03_unrelated_keys_only():
    """V2-298-BB-03: chỉ chứa khóa ngoài TEAM_PERMISSION_FIELDS -> ValidationError."""
    with pytest.raises(ValidationError, match="Please pick at least one permission"):
        validate_team_has_permission({"name": "Reviewers"})

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_298_BB_04_boundary_zero_permissions():
    """V2-298-BB-04 (Biên): 0 quyền bật -> ValidationError."""
    with pytest.raises(ValidationError, match="Please pick at least one permission"):
        validate_team_has_permission({})

def test_V2_298_BB_05_boundary_one_permission():
    """V2-298-BB-05 (Biên): 1 quyền bật -> hợp lệ."""
    assert validate_team_has_permission({TEAM_PERMISSION_FIELDS[0]: True}) is None

def test_V2_298_BB_06_near_boundary_two_permissions():
    """V2-298-BB-06 (Cận biên): 2 quyền bật -> hợp lệ."""
    data = {field: True for field in TEAM_PERMISSION_FIELDS[:2]}
    assert validate_team_has_permission(data) is None

def test_V2_298_BB_07_near_boundary_five_permissions():
    """V2-298-BB-07 (Cận biên): 5 quyền bật (max - 1) -> hợp lệ."""
    data = {field: True for field in TEAM_PERMISSION_FIELDS[:5]}
    assert validate_team_has_permission(data) is None

def test_V2_298_BB_08_boundary_six_permissions():
    """V2-298-BB-08 (Biên): 6 quyền bật (max) -> hợp lệ."""
    data = {field: True for field in TEAM_PERMISSION_FIELDS}
    assert validate_team_has_permission(data) is None
```
