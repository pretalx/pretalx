# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-240` (`ProfilePictureField.has_changed`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/fields.py` (dòng 352–355)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_240_ProfilePictureField_has_changed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-240-WB-01 | `START → 1 → 3 → EXIT` | L353→L355 (Sai) |
| P2 | V2-240-WB-02 | `START → 1 → 2 → EXIT` | L353→L354 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-240-WB-01 | P1 | `test_V2_240_C2_branch_L353_false_dict_keep_and_change` | Gọi `test_V2_240_C2_branch_L353_false_dict_keep_and_change` | assert ProfilePictureField.has_changed(SimpleNamespace(), None, {'action': 'keep'}) is False; assert ProfilePictureField.has_changed(SimpleNamespace(), None, {'action': 'upload'}) is True | L353→L355 (Sai) | Pass |
| V2-240-WB-02 | P2 | `test_V2_240_C2_branch_L353_true_not_dict` | Gọi `test_V2_240_C2_branch_L353_true_not_dict` | assert ProfilePictureField.has_changed(SimpleNamespace(), None, ['not-a-dict']) is False | L353→L354 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_240_ProfilePictureField_has_changed.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_240_ProfilePictureField_has_changed.py
# V2-240 (ProfilePictureField.has_changed) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.common.forms.fields import ProfilePictureField

pytestmark = pytest.mark.unit


def test_V2_240_C2_branch_L353_true_not_dict():
    """Nhánh L353→L354 (Đúng): not isinstance(data, dict) -> trả về False."""
    assert ProfilePictureField.has_changed(SimpleNamespace(), None, ["not-a-dict"]) is False


def test_V2_240_C2_branch_L353_false_dict_keep_and_change():
    """Nhánh L353→L355 (Sai): data là dict -> kiểm tra data.get('action', 'keep') != 'keep'."""
    assert ProfilePictureField.has_changed(SimpleNamespace(), None, {"action": "keep"}) is False
    assert ProfilePictureField.has_changed(SimpleNamespace(), None, {"action": "upload"}) is True
```
