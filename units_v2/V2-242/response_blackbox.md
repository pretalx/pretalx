# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-242` (`ReadOnlyFlag.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_242_ReadOnlyFlag_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.read_only | P1: False → gọi và trả về super().clean(); P2: True → ném forms.ValidationError('You are trying to change read-only data.') | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-242-BB-01` | Phân hoạch | self.read_only: P2 (True) | form.read_only = True | form.clean() | Ném forms.ValidationError với nội dung 'You are trying to change read-only data.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-242-BB-02` | Phân hoạch | self.read_only: P1 (False) | form.read_only = False; super().clean() trả về {'name': 'ok'} | form.clean() | Trả về {'name': 'ok'} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_242_ReadOnlyFlag_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_242_ReadOnlyFlag_clean.py
"""V2-242 (ReadOnlyFlag.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.read_only
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django import forms

from pretalx.common.forms.mixins import ReadOnlyFlag

pytestmark = pytest.mark.unit

class _BaseForm:
    def __init__(self):
        self.fields = {}
        self.super_cleaned = False

    def clean(self):
        self.super_cleaned = True
        return {"name": "ok"}

class _DummyForm(ReadOnlyFlag, _BaseForm):
    pass

def test_V2_242_BB_01_read_only_raises_validation_error():
    form = _DummyForm(read_only=True)
    with pytest.raises(forms.ValidationError, match="You are trying to change read-only data."):
        form.clean()
    assert form.super_cleaned is False

def test_V2_242_BB_02_editable_delegates_to_super_clean():
    form = _DummyForm(read_only=False)
    assert form.clean() == {"name": "ok"}
    assert form.super_cleaned is True
```
