# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-384` (`ReviewScoreCategoryForm.get_label_fields`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 181–184)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-384-WB-01 | `START → 1 → EXIT` | L182→thoát hàm (thoát vòng lặp) |
| P2 | V2-384-WB-02 | `START → 1 → 2 → 1 → EXIT` | L182→L183 (lặp); L182→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-384-WB-01 | P1 | `test_V2_384_C2_L182_loop_zero_times` | form = _FakeForm(label_fields=[], fields={}) | assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [] | L182→thoát hàm (thoát vòng lặp) | Pass |
| V2-384-WB-02 | P2 | `test_V2_384_C2_L182_loop_multiple_times` | form = _FakeForm(label_fields=[{'score': SimpleNamespace(id=3)}, {'score': SimpleNamespac… | assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [('v3', 'l3'), ('v4', 'l4')] | L182→L183 (lặp); L182→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py
from types import SimpleNamespace

from pretalx.submission.interfaces.forms.review import ReviewScoreCategoryForm


class _FakeForm:
    def __init__(self, label_fields, fields):
        self.label_fields = label_fields
        self._fields = fields

    def __getitem__(self, key):
        return self._fields[key]


def test_V2_384_C2_L182_loop_zero_times():
    """Phủ nhánh L182->thoát hàm: vòng lặp 0 lần."""
    form = _FakeForm(label_fields=[], fields={})
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == []


def test_V2_384_C2_L182_loop_multiple_times():
    """Phủ nhánh L182->L183 (lặp) và L182->thoát hàm: vòng lặp 2 lần."""
    form = _FakeForm(
        label_fields=[
            {"score": SimpleNamespace(id=3)},
            {"score": SimpleNamespace(id=4)},
        ],
        fields={"value_3": "v3", "label_3": "l3", "value_4": "v4", "label_4": "l4"},
    )
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [
        ("v3", "l3"),
        ("v4", "l4"),
    ]
```
