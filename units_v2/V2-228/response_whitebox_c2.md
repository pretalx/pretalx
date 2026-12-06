# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-228` (`EventStartpage.can_submit`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/views/event.py` (dòng 59–62)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_228_EventStartpage_can_submit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-228-WB-01 | `START → 1 → 3 → EXIT` | L60→L62 (Sai) |
| P2 | V2-228-WB-02 | `START → 1 → 3 → EXIT` | L60→L62 (Sai) |
| P3 | V2-228-WB-03 | `START → 1 → 2 → EXIT` | L60→L61 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-228-WB-01 | P1 | `test_v2_228_c2_branch_l60_false_with_valid_code` | view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=True)) | assert view.can_submit() is True | L60→L62 (Sai) | Pass |
| V2-228-WB-02 | P2 | `test_v2_228_c2_branch_l60_false_with_invalid_or_none_code` | Gọi `test_v2_228_c2_branch_l60_false_with_invalid_or_none_code` | assert _make_view(is_open=False, access_code=None).can_submit() is False; assert _make_view(is_open=False, access_code=SimpleNamespace(is_valid=False)).can_submit() is False | L60→L62 (Sai) | Pass |
| V2-228-WB-03 | P3 | `test_v2_228_c2_branch_l60_true_returns_true` | view = _make_view(is_open=True, access_code=None) | assert view.can_submit() is True | L60→L61 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_228_EventStartpage_can_submit.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_228_EventStartpage_can_submit.py
# V2-228 (EventStartpage.can_submit) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.views.event import EventStartpage

pytestmark = pytest.mark.unit


def _make_view(is_open, access_code):
    view = object.__new__(EventStartpage)
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            cfp=SimpleNamespace(is_open_without_access_code=is_open)
        )
    )
    view.access_code = access_code
    return view


def test_v2_228_c2_branch_l60_true_returns_true():
    """Nhánh L60->L61 (Đúng): is_open_without_access_code=True -> trả về True."""
    view = _make_view(is_open=True, access_code=None)
    assert view.can_submit() is True


def test_v2_228_c2_branch_l60_false_with_valid_code():
    """Nhánh L60->L62 (Sai): access_code hợp lệ -> trả về True."""
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=True))
    assert view.can_submit() is True


def test_v2_228_c2_branch_l60_false_with_invalid_or_none_code():
    """Nhánh L60->L62 (Sai): access_code là None hoặc is_valid=False -> trả về False."""
    assert _make_view(is_open=False, access_code=None).can_submit() is False
    assert (
        _make_view(is_open=False, access_code=SimpleNamespace(is_valid=False)).can_submit()
        is False
    )
```
