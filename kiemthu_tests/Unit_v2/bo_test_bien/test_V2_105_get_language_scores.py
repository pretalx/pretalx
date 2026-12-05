"""V2-105 (get_language_scores) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `settings.LANGUAGES_INFORMATION`, `po.translated_entries()` so với `pot_ids`, `pot` (`total = len(pot_ids)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-105 (get_language_scores) — Bộ test Hộp đen: Giá trị biên & Cận biên
from pathlib import Path
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import update_translation_percentages as mod


pytestmark = pytest.mark.unit


def _entry(msgid):
    return SimpleNamespace(msgid=msgid, msgctxt=None)


def _setup(settings, monkeypatch, languages, mo_map, po_map):
    settings.LOCALE_PATHS = [Path("/fake/locale")]
    settings.LANGUAGES_INFORMATION = languages

    def fake_pofile(path_str):
        if path_str.endswith("django.pot"):
            return [_entry("a"), _entry("b")]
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
    _setup(settings, monkeypatch, {"de": {}}, {"de": mo}, {po: [_entry("a")]})
    assert mod.get_language_scores() == {"de": 50}


def test_V2_105_BVA_06_translated_two_of_two(settings, monkeypatch):
    mo = str(Path("/fake/locale/de/LC_MESSAGES/django.mo"))
    po = str(Path(mo).with_suffix(".po"))
    _setup(settings, monkeypatch, {"de": {}}, {"de": mo}, {po: [_entry("a"), _entry("b")]})
    assert mod.get_language_scores() == {"de": 100}
