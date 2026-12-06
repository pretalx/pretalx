# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-225` (`DedraftMixin.get_form_kwargs`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 354–358)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_225_DedraftMixin_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-225-WB-01 | `START → 1 → 2 → 3 → EXIT` | L356→L357 (Đúng) |
| P2 | V2-225-WB-02 | `START → 1 → 3 → EXIT` | L356→L358 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-225-WB-01 | P1 | `test_v2_225_c2_branch_l356_true_sets_dedraft_key` | draft = SimpleNamespace(pk=10); view = _DedraftView(); view.dedraft_key = 'instance' (+2 thiết lập) | assert result == {'prefix': 'info', 'instance': draft} | L356→L357 (Đúng) | Pass |
| V2-225-WB-02 | P2 | `test_v2_225_c2_branch_l356_false_skips_dedraft_key` | view = _DedraftView(); view.dedraft_key = 'instance'; view.dedraft_submission = None (+1 thiết lập) | assert result == {'prefix': 'info'} | L356→L358 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_225_DedraftMixin_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_225_DedraftMixin_get_form_kwargs.py
# V2-225 (DedraftMixin.get_form_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import DedraftMixin

pytestmark = pytest.mark.unit


class _BaseFormView:
    def get_form_kwargs(self):
        return {"prefix": "info"}


class _DedraftView(DedraftMixin, _BaseFormView):
    pass


def test_v2_225_c2_branch_l356_true_sets_dedraft_key():
    """Nhánh L356->L357 (Đúng): self.dedraft_submission truthy -> gán result[self.dedraft_key]."""
    draft = SimpleNamespace(pk=10)
    view = _DedraftView()
    view.dedraft_key = "instance"
    view.dedraft_submission = draft

    result = view.get_form_kwargs()

    assert result == {"prefix": "info", "instance": draft}


def test_v2_225_c2_branch_l356_false_skips_dedraft_key():
    """Nhánh L356->L358 (Sai): self.dedraft_submission falsy -> trả về result không sửa."""
    view = _DedraftView()
    view.dedraft_key = "instance"
    view.dedraft_submission = None

    result = view.get_form_kwargs()

    assert result == {"prefix": "info"}
```
