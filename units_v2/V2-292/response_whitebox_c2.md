# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-292` (`BaseEventExtraLinkFormSet.get_queryset`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 424–427)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-292-WB-01 | `START → 1 → 2 → 3 → EXIT` | L425→L426 (Đúng) |
| P2 | V2-292-WB-02 | `START → 1 → 3 → EXIT` | L425→L427 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-292-WB-01 | P1 | `test_V2_292_C2_branch_L425_true_not_hasattr` | filtered = ['link1']; base_qs = MagicMock(); base_qs.filter.return_value = filtered (+2 thiết lập) | assert obj.get_queryset() == filtered; base_qs.filter.assert_called_once_with(role='header') | L425→L426 (Đúng) | Pass |
| V2-292-WB-02 | P2 | `test_V2_292_C2_branch_L425_false_hasattr` | super_mock = MagicMock(); obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet); obj._queryset = ['cached'] | assert obj.get_queryset() == ['cached']; super_mock.assert_not_called() | L425→L427 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py
"""V2-292 · BaseEventExtraLinkFormSet.get_queryset — Bộ test Hộp trắng C2 (100% nhánh)."""

from unittest.mock import MagicMock

from django import forms

from pretalx.event.interfaces.forms.event import BaseEventExtraLinkFormSet


def test_V2_292_C2_branch_L425_true_not_hasattr(monkeypatch):
    """Nhánh C2 #1: L425→L426 (Đúng: chưa có _queryset -> truy vấn và lọc theo role)."""
    filtered = ["link1"]
    base_qs = MagicMock()
    base_qs.filter.return_value = filtered
    monkeypatch.setattr(forms.BaseInlineFormSet, "get_queryset", lambda self: base_qs)

    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)
    obj.role = "header"

    assert obj.get_queryset() == filtered
    base_qs.filter.assert_called_once_with(role="header")


def test_V2_292_C2_branch_L425_false_hasattr(monkeypatch):
    """Nhánh C2 #2: L425→L427 (Sai: đã có _queryset -> trả về trực tiếp)."""
    super_mock = MagicMock()
    monkeypatch.setattr(forms.BaseInlineFormSet, "get_queryset", super_mock)

    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)
    obj._queryset = ["cached"]

    assert obj.get_queryset() == ["cached"]
    super_mock.assert_not_called()
```
