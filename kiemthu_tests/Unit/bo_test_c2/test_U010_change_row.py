# U010 (change_row) — Bộ test Hộp trắng (C2)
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


def test_change_row_label_resolution_and_explicit_display():
    question = SimpleNamespace(question="favorite color?")
    res_question = change_row(
        _context(locale=None),
        "answer",
        {"question": question, "old": "a", "new": "b", "old_display": "Red"},
        _log(),
    )
    assert res_question["rows"][0]["label"] == "favorite color?"
    assert res_question["rows"][0]["old"] == "Red"
    assert res_question["rows"][0]["new"] == "b"

    res_fallback_label = change_row(
        _context(),
        "custom_field",
        {"old": "x", "new": "y", "new_display": "Why"},
        _log(),
    )
    assert res_fallback_label["rows"][0]["label"] == "Custom_field"
    assert res_fallback_label["rows"][0]["old"] == "x"
    assert res_fallback_label["rows"][0]["new"] == "Why"


@pytest.mark.parametrize(
    "change",
    (
        {"field": models.BooleanField(), "old": True, "new": False},
        {"form_field": forms.BooleanField(), "old": False, "new": True},
    ),
)
def test_change_row_boolean_fields(change):
    result = change_row(_context(), "active", change, _log())
    row = result["rows"][0]
    expected_old = BooleanColumn.TRUE_MARK if change["old"] else BooleanColumn.FALSE_MARK
    expected_new = BooleanColumn.TRUE_MARK if change["new"] else BooleanColumn.FALSE_MARK
    assert row["old"] == expected_old
    assert row["new"] == expected_new


def test_change_row_choices_from_change_and_form_field():
    res_dict = change_row(
        _context(),
        "state",
        {"label": "state", "choices": {"a": "Alpha", "b": "Beta"}, "old": "a", "new": "b"},
        _log(),
    )
    assert res_dict["rows"][0]["old"] == "Alpha"
    assert res_dict["rows"][0]["new"] == "Beta"

    res_form = change_row(
        _context(),
        "state",
        {
            "form_field": forms.ChoiceField(choices=[("1", "One"), ("2", "Two")]),
            "old": "1",
            "new": "2",
        },
        _log(),
    )
    assert res_form["rows"][0]["old"] == "One"
    assert res_form["rows"][0]["new"] == "Two"


def test_change_row_list_and_tuple_values():
    res = change_row(
        _context(),
        "tags",
        {"old": ["a", "b"], "new": ("c",)},
        _log(),
    )
    assert res["rows"][0]["old"] == "a, b"
    assert res["rows"][0]["new"] == "c"


def test_change_row_model_get_display():
    class DummyObj:
        pk = 5
        status = "init"

        def get_status_display(self):
            return f"Display:{self.status}"

    res = change_row(
        _context(),
        "status",
        {"old": "draft", "new": "live"},
        _log(content_object=DummyObj()),
    )
    assert res["rows"][0]["old"] == "Display:draft"
    assert res["rows"][0]["new"] == "Display:live"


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


def test_change_row_default_and_file_field_diffs():
    res_text = change_row(
        _context(),
        "abstract",
        {"old": "Old text", "new": "New text"},
        _log(),
    )
    assert res_text["rows"][0]["preformatted"] is False
    assert res_text["rows"][0]["diff_data"] is not None

    res_file = change_row(
        _context(),
        "image",
        {"field": models.FileField(), "old": "a.png", "new": "b.png"},
        _log(),
    )
    assert res_file["rows"][0]["preformatted"] is True
    assert res_file["rows"][0]["diff_data"] is not None
