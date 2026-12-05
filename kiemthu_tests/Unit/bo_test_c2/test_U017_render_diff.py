# U017 (render_diff) — Bộ test Hộp trắng (C2)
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


import pytest
from pretalx.common.text import diff


pytestmark = pytest.mark.unit


def test_render_diff_non_diff_without_markdown():
    result = diff.render_diff(None, "*new*", markdown=False)

    assert result == {"is_diff": False}


def test_render_diff_markdown_diff_invokes_render_markdown(monkeypatch):
    monkeypatch.setattr(diff, "render_markdown", lambda value: f"<rendered>{value}</rendered>")

    result = diff.render_diff("*hello* old", "*hello* new", markdown=True)

    assert result["is_diff"] is True
    assert result["old_html"].startswith("<rendered>")
    assert "<del>old</del>" in result["old_html"]
    assert result["new_html"].startswith("<rendered>")
    assert "<ins>new</ins>" in result["new_html"]
