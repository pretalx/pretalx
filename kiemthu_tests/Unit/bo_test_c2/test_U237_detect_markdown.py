# U237 (detect_markdown) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from django.db import models
from pretalx.common.tables import BooleanColumn
from pretalx.common.templatetags.history import change_row


pytestmark = pytest.mark.unit

def _context(locale="en"):
    event = SimpleNamespace(locale=locale) if locale is not None else None
    return {"request": SimpleNamespace(event=event)}

def _log(content_object=None):
    return SimpleNamespace(content_object=content_object or SimpleNamespace())


def test_change_row_localized_dict_diffs():
    res_single = change_row(
        _context(locale="de"),
        "title",
        {"old": "Hello", "new": {"en": "World"}},
        _log(),
    )
    assert len(res_single["rows"]) == 1
    assert res_single["rows"][0]["language"] == "en"
    assert res_single["rows"][0]["old"] == "Hello"
    assert res_single["rows"][0]["new"] == "World"
    assert res_single["rows"][0]["rowspan"] == 1

    res_multi = change_row(
        _context(locale="fr"),
        "title",
        {"old": {"en": "Hi", "de": "Hallo"}, "new": "Bonjour"},
        _log(),
    )
    langs = {row["language"]: row for row in res_multi["rows"]}
    assert set(langs.keys()) == {"en", "de", "fr"}
    assert langs["fr"]["new"] == "Bonjour"
    assert res_multi["rows"][0]["rowspan"] == 3
