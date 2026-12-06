# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-145` (`JsonSubfieldMixin.save`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 82–94)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_145_JsonSubfieldMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-145-WB-01 | `START → 1 → 2 → 4 → 5 → 6 → EXIT` | L83→L84 (Đúng); L92→L93 (Đúng) |
| P2 | V2-145-WB-02 | `START → 1 → 3 → 4 → 6 → EXIT` | L83→L86 (Sai); L92→L94 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-145-WB-01 | P1 | `test_c2_super_save_true_and_commit_true` | inst = MagicMock(); form = _WithSuper(inst) | assert form.save() is inst; assert len(form.calls) == 1; assert form.applied == 1 (+1 assert) | L83→L84 (Đúng); L92→L93 (Đúng) | Pass |
| V2-145-WB-02 | P2 | `test_c2_super_save_false_and_commit_false` | inst = MagicMock(); form = _WithoutSuper(inst) | assert form.save(commit=False) is inst; assert form.applied == 1; inst.save.assert_not_called() | L83→L86 (Sai); L92→L94 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_145_JsonSubfieldMixin_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_145_JsonSubfieldMixin_save.py
# V2-145 (JsonSubfieldMixin.save) — Bộ test Hộp trắng (C2)
from unittest.mock import MagicMock
import pytest
from pretalx.common.forms.mixins import JsonSubfieldMixin

pytestmark = pytest.mark.unit


class _BaseWithSave:
    def __init__(self, inst):
        self._inst = inst
        self.calls = []

    def save(self, *args, **kwargs):
        self.calls.append((args, kwargs))
        return self._inst


class _WithSuper(JsonSubfieldMixin, _BaseWithSave):
    def __init__(self, inst):
        _BaseWithSave.__init__(self, inst)
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1


class _WithoutSuper(JsonSubfieldMixin):
    def __init__(self, inst):
        self.instance = inst
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1


def test_c2_super_save_true_and_commit_true():
    # L83->L84 (Đúng), L92->L93 (Đúng)
    inst = MagicMock()
    form = _WithSuper(inst)
    assert form.save() is inst
    assert len(form.calls) == 1
    assert form.applied == 1
    inst.save.assert_called_once()


def test_c2_super_save_false_and_commit_false():
    # L83->L86 (Sai), L92->L94 (Sai)
    inst = MagicMock()
    form = _WithoutSuper(inst)
    assert form.save(commit=False) is inst
    assert form.applied == 1
    inst.save.assert_not_called()
```
