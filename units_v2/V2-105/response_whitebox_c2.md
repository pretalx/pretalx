# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-105` (`get_language_scores`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/management/commands/update_translation_percentages.py` (dòng 14–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_105_get_language_scores.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-105-WB-01 | `START → 1 → 2 → 8 → EXIT` | L21→L37 (thoát vòng lặp) |
| P2 | V2-105-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 8 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → 8 → EXIT ; START → 1 → 2 → 3 → 5 → 7 → 2 → 8 → EXIT` | L21→L22 (lặp); L21→L37 (thoát vòng lặp); L22→L23 (Đúng); L22→L25 (Sai); L27→L28 (Đúng); L27→L30 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-105-WB-01 | P1 | `test_c2_zero_languages_loop_exit` | settings.LOCALE_PATHS = [Path('/fake/locale')]; settings.LANGUAGES_INFORMATION = {} | assert mod.get_language_scores() == {} | L21→L37 (thoát vòng lặp) | Pass |
| V2-105-WB-02 | P2 | `test_c2_all_branches_en_missing_mo_and_valid_po` | settings.LOCALE_PATHS = [Path('/fake/locale')]; settings.LANGUAGES_INFORMATION = {'en': {}, 'de': {}, 'fr': {}}; mo_fr = str(Path('/fake/locale/fr/LC_MESSAGES/django.mo')) (+2 thiết lập) | assert scores == {'en': 100, 'de': 0, 'fr': 67} | L21→L22 (lặp); L21→L37 (thoát vòng lặp); L22→L23 (Đúng); L22→L25 (Sai); L27→L28 (Đúng); L27→L30 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_105_get_language_scores.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_105_get_language_scores.py
# V2-105 (get_language_scores) — Bộ test Hộp trắng (C2)
from pathlib import Path
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import update_translation_percentages as mod


pytestmark = pytest.mark.unit


def _entry(msgid, msgctxt=None):
    return SimpleNamespace(msgid=msgid, msgctxt=msgctxt)


def test_c2_zero_languages_loop_exit(settings, monkeypatch):
    # Phủ L21→L37 (thoát vòng lặp 0 lần)
    settings.LOCALE_PATHS = [Path("/fake/locale")]
    settings.LANGUAGES_INFORMATION = {}
    monkeypatch.setattr(mod.polib, "pofile", lambda p: [_entry("x")])
    assert mod.get_language_scores() == {}


def test_c2_all_branches_en_missing_mo_and_valid_po(settings, monkeypatch):
    # Phủ L21→L22 (lặp nhiều lần), L22→L23 (en Đúng), L22→L25 (Sai),
    # L27→L28 (not mo_path Đúng), L27→L30 (Sai), L21→L37 (thoát sau lặp)
    settings.LOCALE_PATHS = [Path("/fake/locale")]
    settings.LANGUAGES_INFORMATION = {"en": {}, "de": {}, "fr": {}}

    mo_fr = str(Path("/fake/locale/fr/LC_MESSAGES/django.mo"))
    po_fr = str(Path(mo_fr).with_suffix(".po"))

    def fake_pofile(path_str):
        if path_str.endswith("django.pot"):
            return [_entry("a"), _entry("b"), _entry("c")]
        assert path_str == po_fr
        return SimpleNamespace(
            translated_entries=lambda: [_entry("a"), _entry("b"), _entry("extra")]
        )

    monkeypatch.setattr(mod.polib, "pofile", fake_pofile)
    monkeypatch.setattr(
        mod,
        "gettext_module",
        SimpleNamespace(
            find=lambda domain, localedir=None, languages=None: mo_fr
            if languages == ["fr"]
            else None
        ),
    )

    scores = mod.get_language_scores()
    assert scores == {"en": 100, "de": 0, "fr": 67}
```
