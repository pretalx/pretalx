# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-274` (`CRUDView.get_form_kwargs`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 429–435)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_274_CRUDView_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-274-WB-01 | `START → 1 → 3 → EXIT` | L432→L435 (Sai) |
| P2 | V2-274-WB-02 | `START → 1 → 2 → 3 → EXIT` | L432→L433 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-274-WB-01 | P1 | `test_c2_branch_L432_L435_returns_empty_dict` | view = SimpleNamespace(request=SimpleNamespace(event=None), form_class=_OtherForm) | assert CRUDView.get_form_kwargs(view) == {} | L432→L435 (Sai) | Pass |
| V2-274-WB-02 | P2 | `test_c2_branch_L432_L433_adds_locales_and_event` | event = SimpleNamespace(locales=['en']); view = SimpleNamespace(request=SimpleNamespace(event=event), form_class=_I18nSubForm) | assert CRUDView.get_form_kwargs(view) == {'locales': ['en'], 'event': event} | L432→L433 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_274_CRUDView_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_274_CRUDView_get_form_kwargs.py
# V2-274 (CRUDView.get_form_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.forms.mixins import PretalxI18nModelForm
from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


class _I18nSubForm(PretalxI18nModelForm):
    pass


class _OtherForm:
    pass


def test_c2_branch_L432_L433_adds_locales_and_event():
    event = SimpleNamespace(locales=["en"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=_I18nSubForm,
    )
    assert CRUDView.get_form_kwargs(view) == {"locales": ["en"], "event": event}


def test_c2_branch_L432_L435_returns_empty_dict():
    view = SimpleNamespace(
        request=SimpleNamespace(event=None),
        form_class=_OtherForm,
    )
    assert CRUDView.get_form_kwargs(view) == {}
```
