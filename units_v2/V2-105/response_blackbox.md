# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-105` (`get_language_scores`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/management/commands/update_translation_percentages.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_105_get_language_scores.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách ngôn ngữ cấu hình (`settings.LANGUAGES_INFORMATION`) | Số lượng phần tử (bước nhảy 1) | 3 ngôn ngữ | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |
| Số mục đã dịch khớp `pot_ids` (`po.translated_entries()`) | Số lượng phần tử (bước nhảy 1) | 1 mục khớp | với `total=2`: `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (`=total`) |
| Tập mục gốc trong `django.pot` (`pot_ids`) | Số lượng phần tử (bước nhảy 1) | 2 mục | `0` (biên gây `ZeroDivisionError`, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đường dẫn tệp biên dịch `.mo` (`mo_path`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách ngôn ngữ cấu hình (`settings.LANGUAGES_INFORMATION`) | P1: rỗng {}; P2: chứa "en"; P3: chứa mã ngôn ngữ khác "en" | — |
| Đường dẫn tệp biên dịch `.mo` (`mo_path`) | P1: None (không có .mo); P2: có đường dẫn .mo | — |
| Số mục đã dịch khớp `pot_ids` (`po.translated_entries()`) | P1: không có mục nào khớp pot_ids (0%); P2: khớp một phần (gồm cả mục thừa ngoài pot_ids); P3: khớp toàn bộ (100%) | — |
| Tập mục gốc trong `django.pot` (`pot_ids`) | P1: total > 0 | P2: total == 0 (với ngôn ngữ có .mo → ZeroDivisionError) |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-105-BB-01` | Phân hoạch | LANGUAGES_INFORMATION: P1 ({}) | pot có 2 mục | get_language_scores() | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-02` | Phân hoạch | LANGUAGES_INFORMATION: P2 ({'en': {}}) | pot có 2 mục | get_language_scores() | Trả về {'en': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-03` | Phân hoạch | LANGUAGES_INFORMATION: P3 ({'de': {}}); mo_path: P1 (None) | gettext_module.find trả về None | get_language_scores() | Trả về {'de': 0} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-04` | Phân hoạch | LANGUAGES_INFORMATION: P3 ({'fr': {}}); mo_path: P2; po: P2 (khớp 1/2 + 1 entry thừa) | pot có 2 mục; po có 1 mục khớp và 1 mục ngoài pot_ids | get_language_scores() | Trả về {'fr': 50} (bỏ qua entry không thuộc pot_ids) | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-05` | Phân hoạch | LANGUAGES_INFORMATION: P3 ({'vi': {}}); mo_path: P2; po: P3 (khớp 100%) | pot có 2 mục; po dịch đủ cả 2 | get_language_scores() | Trả về {'vi': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-06` | Phân hoạch | pot: P2 (total == 0 với ngôn ngữ có .mo) | pot=[], LANGUAGES_INFORMATION={'de': {}}, mo_path tồn tại | get_language_scores() | Ném ZeroDivisionError | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-01` | Biên | len(LANGUAGES_INFORMATION) = 0 | pot có 2 mục; LANGUAGES_INFORMATION={} | get_language_scores() | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-02` | Cận biên | len(LANGUAGES_INFORMATION) = 1 | pot có 2 mục; LANGUAGES_INFORMATION={'en': {}} | get_language_scores() | Trả về {'en': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-03` | Cận biên | len(LANGUAGES_INFORMATION) = 2 | pot có 2 mục; LANGUAGES_INFORMATION={'en': {}, 'de': {}}, de không có .mo | get_language_scores() | Trả về {'en': 100, 'de': 0} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-04` | Biên | translated = 0 (với total = 2) | LANGUAGES_INFORMATION={'de': {}}, po.translated_entries()=[] | get_language_scores() | Trả về {'de': 0} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-05` | Cận biên | translated = 1 (với total = 2) | LANGUAGES_INFORMATION={'de': {}}, 1/2 mục khớp pot_ids | get_language_scores() | Trả về {'de': 50} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-06` | Biên | translated = total = 2 | LANGUAGES_INFORMATION={'de': {}}, 2/2 mục khớp pot_ids | get_language_scores() | Trả về {'de': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-07` | Biên | len(pot_ids) = 0 (biên lỗi; không thể < 0) | pot=[], LANGUAGES_INFORMATION={'de': {}}, de có .mo | get_language_scores() | Ném ZeroDivisionError | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-08` | Cận biên | len(pot_ids) = 1 (0+1 hợp lệ nhỏ nhất) | pot có 1 mục, LANGUAGES_INFORMATION={'de': {}}, 1/1 mục khớp | get_language_scores() | Trả về {'de': 100} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_105_get_language_scores.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_105_get_language_scores.py
"""V2-105 (get_language_scores) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): settings.LANGUAGES_INFORMATION, po.translated_entries() so với pot_ids, pot (total = len(pot_ids)), `po.translated_entries()` so với `pot_ids`, `pot` (`total = len(pot_ids)`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): gettext_module.find(...) (mo_path), `gettext_module.find(...)` (`mo_path`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from pathlib import Path
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import update_translation_percentages as mod

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _entry(msgid, msgctxt=None):
    return SimpleNamespace(msgid=msgid, msgctxt=msgctxt)

def _setup_env(settings, monkeypatch, *, languages, pot_entries, mo_map, po_map):
    localedir = Path("/fake/locale")
    settings.LOCALE_PATHS = [localedir]
    settings.LANGUAGES_INFORMATION = languages

    def fake_pofile(path_str):
        if path_str.endswith("django.pot"):
            return pot_entries
        entries = po_map[path_str]
        return SimpleNamespace(translated_entries=lambda: entries)

    monkeypatch.setattr(mod.polib, "pofile", fake_pofile)
    monkeypatch.setattr(
        mod,
        "gettext_module",
        SimpleNamespace(
            find=lambda domain, localedir=None, languages=None: mo_map.get(languages[0])
        ),
    )

def test_V2_105_BB_01_empty_languages(settings, monkeypatch):
    _setup_env(
        settings,
        monkeypatch,
        languages={},
        pot_entries=[_entry("a"), _entry("b")],
        mo_map={},
        po_map={},
    )
    assert mod.get_language_scores() == {}

def test_V2_105_BB_02_english_always_100(settings, monkeypatch):
    _setup_env(
        settings,
        monkeypatch,
        languages={"en": {}},
        pot_entries=[_entry("a"), _entry("b")],
        mo_map={},
        po_map={},
    )
    assert mod.get_language_scores() == {"en": 100}

def test_V2_105_BB_03_missing_mo_returns_zero(settings, monkeypatch):
    _setup_env(
        settings,
        monkeypatch,
        languages={"de": {}},
        pot_entries=[_entry("a"), _entry("b")],
        mo_map={},
        po_map={},
    )
    assert mod.get_language_scores() == {"de": 0}

def test_V2_105_BB_04_partial_translation_ignores_extra_entries(settings, monkeypatch):
    mo = str(Path("/fake/locale/fr/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup_env(
        settings,
        monkeypatch,
        languages={"fr": {}},
        pot_entries=[_entry("a"), _entry("b")],
        mo_map={"fr": mo},
        po_map={po: [_entry("a"), _entry("obsolete")]},
    )
    assert mod.get_language_scores() == {"fr": 50}

def test_V2_105_BB_05_full_translation_100(settings, monkeypatch):
    mo = str(Path("/fake/locale/vi/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup_env(
        settings,
        monkeypatch,
        languages={"vi": {}},
        pot_entries=[_entry("a", "ctx"), _entry("b")],
        mo_map={"vi": mo},
        po_map={po: [_entry("a", "ctx"), _entry("b")]},
    )
    assert mod.get_language_scores() == {"vi": 100}

def test_V2_105_BB_06_empty_pot_raises_zero_division(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup_env(
        settings,
        monkeypatch,
        languages={"de": {}},
        pot_entries=[],
        mo_map={"de": mo},
        po_map={po: []},
    )
    with pytest.raises(ZeroDivisionError):
        mod.get_language_scores()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _entry_bva(msgid):
    return SimpleNamespace(msgid=msgid, msgctxt=None)

def _setup(settings, monkeypatch, languages, mo_map, po_map, pot_entries=None):
    settings.LOCALE_PATHS = [Path("/fake/locale")]
    settings.LANGUAGES_INFORMATION = languages
    pot_data = [_entry_bva("a"), _entry_bva("b")] if pot_entries is None else pot_entries

    def fake_pofile(path_str):
        if path_str.endswith("django.pot"):
            return pot_data
        return SimpleNamespace(translated_entries=lambda: po_map[path_str])

    monkeypatch.setattr(mod.polib, "pofile", fake_pofile)
    monkeypatch.setattr(
        mod,
        "gettext_module",
        SimpleNamespace(
            find=lambda domain, localedir=None, languages=None: mo_map.get(languages[0])
        ),
    )

def test_V2_105_BVA_01_zero_languages(settings, monkeypatch):
    _setup(settings, monkeypatch, {}, {}, {})
    assert mod.get_language_scores() == {}

def test_V2_105_BVA_02_one_language(settings, monkeypatch):
    _setup(settings, monkeypatch, {"en": {}}, {}, {})
    assert mod.get_language_scores() == {"en": 100}

def test_V2_105_BVA_03_two_languages(settings, monkeypatch):
    _setup(settings, monkeypatch, {"en": {}, "de": {}}, {}, {})
    assert mod.get_language_scores() == {"en": 100, "de": 0}

def test_V2_105_BVA_04_translated_zero(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup(settings, monkeypatch, {"de": {}}, {"de": mo}, {po: []})
    assert mod.get_language_scores() == {"de": 0}

def test_V2_105_BVA_05_translated_one_of_two(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup(settings, monkeypatch, {"de": {}}, {"de": mo}, {po: [_entry_bva("a")]})
    assert mod.get_language_scores() == {"de": 50}

def test_V2_105_BVA_06_translated_two_of_two(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup(settings, monkeypatch, {"de": {}}, {"de": mo}, {po: [_entry_bva("a"), _entry_bva("b")]})
    assert mod.get_language_scores() == {"de": 100}

def test_V2_105_BVA_07_pot_zero_entries(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup(settings, monkeypatch, {"de": {}}, {"de": mo}, {po: []}, pot_entries=[])
    with pytest.raises(ZeroDivisionError):
        mod.get_language_scores()

def test_V2_105_BVA_08_pot_one_entry(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup(
        settings,
        monkeypatch,
        {"de": {}},
        {"de": mo},
        {po: [_entry_bva("a")]},
        pot_entries=[_entry_bva("a")],
    )
    assert mod.get_language_scores() == {"de": 100}
```
