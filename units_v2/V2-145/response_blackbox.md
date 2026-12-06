# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-145` (`JsonSubfieldMixin.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_145_JsonSubfieldMixin_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Super().save (lớp cha trong MRO) | P1: lớp cha có save → gọi super().save(*args, **kwargs) lấy instance; P2: lớp cha không có save → lấy self.instance | — |
| Tham số bổ sung["commit"] | P1: không truyền (mặc định True) → gọi instance.save(); P2: commit=True → gọi instance.save(); P3: commit=False → không gọi instance.save() | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-145-BB-01` | Phân hoạch | super().save: P1 (có); commit: P1 (mặc định True) | Lớp con (JsonSubfieldMixin, BaseWithSave), BaseWithSave.save trả về inst | form.save("arg1", extra=1) | Gọi super().save("arg1", extra=1), gọi _apply_json_subfields(), gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-02` | Phân hoạch | super().save: P1 (có); commit: P3 (False) | Lớp con (JsonSubfieldMixin, BaseWithSave), BaseWithSave.save trả về inst | form.save(commit=False) | Gọi super().save(commit=False), gọi _apply_json_subfields(), không gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-03` | Phân hoạch | super().save: P2 (không có); commit: P2 (True) | Lớp con chỉ kế thừa JsonSubfieldMixin, có self.instance = inst | form.save(commit=True) | Không gọi super().save, gọi _apply_json_subfields(), gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-04` | Phân hoạch | super().save: P2 (không có); commit: P3 (False) | Lớp con chỉ kế thừa JsonSubfieldMixin, có self.instance = inst | form.save(commit=False) | Không gọi super().save, gọi _apply_json_subfields(), không gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_145_JsonSubfieldMixin_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_145_JsonSubfieldMixin_save.py
"""V2-145 (JsonSubfieldMixin.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): super().save (lớp cha trong MRO), kwargs["commit"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from pretalx.common.forms.mixins import JsonSubfieldMixin

pytestmark = pytest.mark.unit

class _BaseWithSave:
    def __init__(self, instance):
        self._returned = instance
        self.super_calls = []

    def save(self, *args, **kwargs):
        self.super_calls.append((args, kwargs))
        return self._returned

class _FormWithSuperSave(JsonSubfieldMixin, _BaseWithSave):
    def __init__(self, instance):
        _BaseWithSave.__init__(self, instance)
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1

class _FormWithoutSuperSave(JsonSubfieldMixin):
    def __init__(self, instance):
        self.instance = instance
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1

def test_V2_145_BB_01_super_save_default_commit():
    inst = MagicMock()
    form = _FormWithSuperSave(inst)
    res = form.save("arg1", extra=1)
    assert res is inst
    assert form.super_calls == [(("arg1",), {"extra": 1})]
    assert form.applied == 1
    inst.save.assert_called_once_with()

def test_V2_145_BB_02_super_save_commit_false():
    inst = MagicMock()
    form = _FormWithSuperSave(inst)
    res = form.save(commit=False)
    assert res is inst
    assert form.super_calls == [((), {"commit": False})]
    assert form.applied == 1
    inst.save.assert_not_called()

def test_V2_145_BB_03_no_super_save_commit_true():
    inst = MagicMock()
    form = _FormWithoutSuperSave(inst)
    res = form.save(commit=True)
    assert res is inst
    assert form.applied == 1
    inst.save.assert_called_once_with()

def test_V2_145_BB_04_no_super_save_commit_false():
    inst = MagicMock()
    form = _FormWithoutSuperSave(inst)
    res = form.save(commit=False)
    assert res is inst
    assert form.applied == 1
    inst.save.assert_not_called()
```
