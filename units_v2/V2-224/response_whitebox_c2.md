# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-224` (`BaseCfPStep.get_prev_url`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 72–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_224_BaseCfPStep_get_prev_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-224-WB-01 | `START → 1 → 2 → EXIT` | L74→L75 (Đúng) |
| P2 | V2-224-WB-02 | `START → 1 → EXIT` | L74→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-224-WB-01 | P1 | `test_v2_224_c2_branch_l74_true_prev_exists` | captured = {}; prev = SimpleNamespace(get_step_url=get_step_url); step = SimpleNamespace(get_prev_applicable=lambda req: prev) (+2 thiết lập) | assert result == '/prev-step/'; assert captured['call'] == (req, {'draft': False}) | L74→L75 (Đúng) | Pass |
| V2-224-WB-02 | P2 | `test_v2_224_c2_branch_l74_false_prev_none` | step = SimpleNamespace(get_prev_applicable=lambda req: None); result = BaseCfPStep.get_prev_url(step, SimpleNamespace()) | assert result is None | L74→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_224_BaseCfPStep_get_prev_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_224_BaseCfPStep_get_prev_url.py
# V2-224 (BaseCfPStep.get_prev_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import BaseCfPStep

pytestmark = pytest.mark.unit


def test_v2_224_c2_branch_l74_true_prev_exists():
    """Nhánh L74->L75 (Đúng): prev truthy -> trả về prev.get_step_url(request, query={'draft': False})."""
    captured = {}

    def get_step_url(request, query):
        captured["call"] = (request, query)
        return "/prev-step/"

    prev = SimpleNamespace(get_step_url=get_step_url)
    step = SimpleNamespace(get_prev_applicable=lambda req: prev)
    req = SimpleNamespace()

    result = BaseCfPStep.get_prev_url(step, req)

    assert result == "/prev-step/"
    assert captured["call"] == (req, {"draft": False})


def test_v2_224_c2_branch_l74_false_prev_none():
    """Nhánh L74->thoát hàm (Sai): prev là None -> trả về None."""
    step = SimpleNamespace(get_prev_applicable=lambda req: None)

    result = BaseCfPStep.get_prev_url(step, SimpleNamespace())

    assert result is None
```
