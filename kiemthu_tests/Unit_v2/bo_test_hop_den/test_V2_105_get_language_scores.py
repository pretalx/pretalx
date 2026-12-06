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
