# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-240` (`ProfilePictureField.has_changed`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_240_ProfilePictureField_has_changed.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Data | P1: không phải dict (None, str, list) → False; P2: dict có action == 'keep' → False; P3: dict không có khóa 'action' (mặc định 'keep') → False; P4: dict có action != 'keep' (vd. 'upload', 'delete') → True | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-240-BB-01` | Phân hoạch | data: P1 (None) | field = ProfilePictureField() | field.has_changed('old.png', None) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-02` | Phân hoạch | data: P1 (str) | field = ProfilePictureField() | field.has_changed('old.png', 'upload') | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-03` | Phân hoạch | data: P2 (action='keep') | field = ProfilePictureField() | field.has_changed('old.png', {'action': 'keep'}) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-04` | Phân hoạch | data: P3 (thiếu khóa 'action') | field = ProfilePictureField() | field.has_changed('old.png', {}) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-05` | Phân hoạch | data: P4 (action='upload') | field = ProfilePictureField() | field.has_changed('old.png', {'action': 'upload'}) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-06` | Phân hoạch | data: P4 (action='delete') | field = ProfilePictureField() | field.has_changed('old.png', {'action': 'delete'}) | True | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_240_ProfilePictureField_has_changed.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_240_ProfilePictureField_has_changed.py
"""V2-240 (ProfilePictureField.has_changed) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.forms.fields import ProfilePictureField

pytestmark = pytest.mark.unit

def test_V2_240_BB_01_none_data_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", None) is False

def test_V2_240_BB_02_str_data_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", "upload") is False

def test_V2_240_BB_03_dict_action_keep_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "keep"}) is False

def test_V2_240_BB_04_dict_missing_action_defaults_to_keep():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {}) is False

def test_V2_240_BB_05_dict_action_upload_returns_true():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "upload"}) is True

def test_V2_240_BB_06_dict_action_delete_returns_true():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "delete"}) is True
```
