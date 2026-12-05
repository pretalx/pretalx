"""V2-105 (get_language_scores) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `settings.LANGUAGES_INFORMATION`, `po.translated_entries()` so với `pot_ids`, `pot` (`total = len(pot_ids)`), `gettext_module.find(...)` (`mo_path`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-105 (get_language_scores) — Bộ test Hộp đen: Phân hoạch
from pathlib import Path
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import update_translation_percentages as mod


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
