# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-029` (`i18n_string`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/utils.py` (dòng 43–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_029_i18n_string.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-029-WB-01 | `START → 1 → 2 → EXIT` | L51→L52 (Đúng) |
| P2 | V2-029-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 9 → 10 → 11 → 10 → 13 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 9 → 10 → 11 → 12 → 10 → 13 → EXIT` | L51→L53 (Sai); L55→L56 (Đúng); L57→L58 (Đúng); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) |
| P3 | V2-029-WB-03 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 10 → 13 → EXIT` | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L60 (Đúng); L63→L67 (thoát vòng lặp) |
| P4 | V2-029-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 10 → 13 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 12 → 10 → 13 → EXIT` | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L61 (Sai); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-029-WB-01 | P1 | `test_c2_L51_true_lazy_i18n_string` | s = LazyI18nString({'en': 'X'}) | assert i18n_string(s, ['de']) is s | L51→L52 (Đúng) | Pass |
| V2-029-WB-02 | P2 | `test_c2_L51_false_L55_true_L57_true_L63_loop_L64_true_and_false` | res = i18n_string(gettext_lazy('Hello'), ['en', 'de']) | assert res.data == {'en': 'Hello', 'de': '[de]Hello'} | L51→L53 (Sai); L55→L56 (Đúng); L57→L58 (Đúng); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) | Pass |
| V2-029-WB-03 | P3 | `test_c2_L55_false_L57_false_L59_true_L63_exit_zero` | res = i18n_string(123, []) | assert res.data == {'en': ''} | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L60 (Đúng); L63→L67 (thoát vòng lặp) | Pass |
| V2-029-WB-04 | P4 | `test_c2_L55_false_L57_false_L59_false_dict_with_existing_and_missing` | res = i18n_string({'en': 'Hi', 'de': 'Hallo'}, ['de', 'fr']) | assert res.data == {'en': 'Hi', 'de': 'Hallo', 'fr': '[fr]Hi'} | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L61 (Sai); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_029_i18n_string.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_029_i18n_string.py
# V2-029 (i18n_string) — Bộ test Hộp trắng (C2)
from contextlib import contextmanager

import pytest
from django.utils.translation import gettext_lazy
from i18nfield.strings import LazyI18nString

from pretalx.cfp.flow import utils as flow_utils
from pretalx.cfp.flow.utils import i18n_string

pytestmark = pytest.mark.unit


@pytest.fixture(autouse=True)
def _patch_language_and_gettext(monkeypatch):
    state = {"lang": "en"}

    @contextmanager
    def _fake_lang(code):
        prev = state["lang"]
        state["lang"] = code
        try:
            yield
        finally:
            state["lang"] = prev

    monkeypatch.setattr(flow_utils, "language", _fake_lang)
    monkeypatch.setattr(flow_utils, "gettext", lambda s: f"[{state['lang']}]{s}")


def test_c2_L51_true_lazy_i18n_string():
    """Phủ nhánh: L51->L52 (Đúng)."""
    s = LazyI18nString({"en": "X"})
    assert i18n_string(s, ["de"]) is s


def test_c2_L51_false_L55_true_L57_true_L63_loop_L64_true_and_false():
    """Phủ nhánh: L51->L53 (Sai), L55->L56 (Đúng), L57->L58 (Đúng),
    L63->L64 (lặp), L63->L67 (thoát), L64->L65 (Đúng), L64->L63 (Sai)."""
    res = i18n_string(gettext_lazy("Hello"), ["en", "de"])
    assert res.data == {"en": "Hello", "de": "[de]Hello"}


def test_c2_L55_false_L57_false_L59_true_L63_exit_zero():
    """Phủ nhánh: L55->L57 (Sai), L57->L59 (Sai), L59->L60 (Đúng), L63->L67 (thoát 0 lần)."""
    res = i18n_string(123, [])
    assert res.data == {"en": ""}


def test_c2_L55_false_L57_false_L59_false_dict_with_existing_and_missing():
    """Phủ nhánh: L55->L57 (Sai), L57->L59 (Sai), L59->L61 (Sai), L64->L63 (Sai), L64->L65 (Đúng)."""
    res = i18n_string({"en": "Hi", "de": "Hallo"}, ["de", "fr"])
    assert res.data == {"en": "Hi", "de": "Hallo", "fr": "[fr]Hi"}
```
