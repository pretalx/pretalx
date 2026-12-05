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
