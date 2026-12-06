# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-063` (`CfPForm.clean_count_length_in`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/cfp.py` (dòng 103–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_063_CfPForm_clean_count_length_in.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-063-WB-01 | `START → 1 → 2 → EXIT` | L105→L106 (Đúng) |
| P2 | V2-063-WB-02 | `START → 1 → 3 → 10 → EXIT` | L105→L109 (Sai); L109→L128 (thoát vòng lặp) |
| P3 | V2-063-WB-03 | `START → 1 → 3 → 4 → 5 → 3 → 10 → EXIT ; START → 1 → 3 → 4 → 6 → 7 → 3 → 10 → EXIT ; START → 1 → 3 → 4 → 6 → 8 → 3 → 10 → EXIT` | L105→L109 (Sai); L109→L110 (lặp); L109→L128 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L113→L114 (Đúng); L113→L115 (Sai); L116→L109 (Sai) |
| P4 | V2-063-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → 9 → EXIT` | L105→L109 (Sai); L109→L110 (lặp); L110→L112 (Sai); L113→L115 (Sai); L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-063-WB-01 | P1 | `test_c2_non_chars_returns_immediately` | form = _make_form('words', {'title': {'max_length': 999}}) | assert CfPForm.clean_count_length_in(form) == 'words' | L105→L106 (Đúng) | Pass |
| V2-063-WB-02 | P2 | `test_c2_chars_empty_fields_zero_iterations` | form = _make_form('chars', {}) | assert CfPForm.clean_count_length_in(form) == 'chars' | L105→L109 (Sai); L109→L128 (thoát vòng lặp) | Pass |
| V2-063-WB-03 | P3 | `test_c2_chars_multiple_fields_skip_and_valid` | field_map = {'abstract': SimpleNamespace(max_length=None, verbose_name='Abstract'), 'titl…; form = _make_form('chars', {'not_configurable': {'max_length': 999}, 'abstract': {'max_le… | assert CfPForm.clean_count_length_in(form) == 'chars' | L105→L109 (Sai); L109→L110 (lặp); L109→L128 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L113→L114 (Đúng); L113→L115 (Sai); L116→L109 (Sai) | Pass |
| V2-063-WB-04 | P4 | `test_c2_chars_length_exceeds_raises_validation_error` | form = _make_form('chars', {'title': {'min_length': 0, 'max_length': 201}}); CfPForm.clean_count_length_in(form) | Ném ngoại lệ (pytest.raises(forms.ValidationError)) | L105→L109 (Sai); L109→L110 (lặp); L110→L112 (Sai); L113→L115 (Sai); L116→L117 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_063_CfPForm_clean_count_length_in.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_063_CfPForm_clean_count_length_in.py
# V2-063 (CfPForm.clean_count_length_in) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms import cfp as cfp_mod
from pretalx.orga.forms.cfp import CfPForm

pytestmark = pytest.mark.unit


def _make_form(count_length_in, fields):
    return SimpleNamespace(
        cleaned_data={"count_length_in": count_length_in},
        instance=SimpleNamespace(fields=fields),
    )


def test_c2_non_chars_returns_immediately():
    # L105->L106 (T)
    form = _make_form("words", {"title": {"max_length": 999}})
    assert CfPForm.clean_count_length_in(form) == "words"


def test_c2_chars_empty_fields_zero_iterations():
    # L105->L109 (F), L109->L128 (0 iterations)
    form = _make_form("chars", {})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_c2_chars_multiple_fields_skip_and_valid(monkeypatch):
    # L109 loop (3x) + exit, L110 (T & F), L113 (T & F), L116->L109 (F)
    field_map = {
        "abstract": SimpleNamespace(max_length=None, verbose_name="Abstract"),
        "title": SimpleNamespace(max_length=200, verbose_name="Title"),
    }
    monkeypatch.setattr(cfp_mod, "get_length_field", lambda key: field_map[key])
    form = _make_form(
        "chars",
        {
            "not_configurable": {"max_length": 999},
            "abstract": {"max_length": 999},
            "title": {"min_length": None, "max_length": 200},
        },
    )
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_c2_chars_length_exceeds_raises_validation_error(monkeypatch):
    # L116->L117 (T)
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 0, "max_length": 201}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)
```
