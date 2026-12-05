# U022 (resolve_log_changes) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel
from pretalx.common import log as log_mod


pytestmark = pytest.mark.unit


def test_resolve_log_changes_returns_none_for_missing_data_changes_or_object():
    assert log_mod.resolve_log_changes(SimpleNamespace(data=None)) is None
    assert log_mod.resolve_log_changes(SimpleNamespace(data={"changes": {}})) is None
    assert (
        log_mod.resolve_log_changes(
            SimpleNamespace(data={"changes": {"a": {"old": 1}}}, content_object=None)
        )
        is None
    )


def test_resolve_log_changes_covers_all_key_and_field_branches(monkeypatch):
    class DummyObj:
        available_content_locales = [("en", "English"), ("de", "Deutsch")]

        class _meta:
            @staticmethod
            def get_field(key):
                if key == "fk":
                    return ForeignKey("auth.User", on_delete=lambda *a: None, verbose_name="User FK")
                if key == "m2m":
                    return ManyToManyField("auth.User", verbose_name="Users M2M")
                if key == "rel":
                    fk_field = ForeignKey("auth.User", on_delete=lambda *a: None)
                    fk_field.model = SimpleNamespace(
                        _meta=SimpleNamespace(verbose_name_plural="Related items")
                    )
                    rel = ManyToOneRel(
                        fk_field,
                        SimpleNamespace(
                            _meta=SimpleNamespace(verbose_name_plural="Related items")
                        ),
                        "id",
                    )
                    return rel
                if key == "title":
                    return CharField(verbose_name="Title")
                raise FieldDoesNotExist()

    monkeypatch.setattr(
        log_mod,
        "settings_form_fields",
        lambda: {
            DummyObj: {
                "locales": SimpleNamespace(label="Locales"),
                "other_form": SimpleNamespace(label="Other Form"),
            }
        },
    )
    monkeypatch.setattr(
        log_mod, "get_locale_name", lambda code, names: f"{names[code]} ({code})"
    )
    monkeypatch.setattr(log_mod, "resolve_foreign_key", lambda f, v: f"fk:{v}")
    monkeypatch.setattr(log_mod, "resolve_many_to_many", lambda f, v: f"m2m:{v}")

    question_obj = SimpleNamespace(question="What is your role?")

    class QuestionQuery:
        def __init__(self, pk):
            self.pk = pk

        def first(self):
            return question_obj if self.pk == "1" else None

    event = SimpleNamespace(questions=SimpleNamespace(filter=lambda pk: QuestionQuery(pk)))
    activitylog = SimpleNamespace(
        content_object=DummyObj(),
        event=event,
        data={
            "changes": {
                "ignored": {"old": "", "new": None},
                "question-1": {"old": "a", "new": "b"},
                "question-99": {"old": "x", "new": "y"},
                "locales": {"old": ["en"], "new": ["de"]},
                "other_form": {"old": "1", "new": "2"},
                "settings.mail_from": {"old": "a@b", "new": "c@d"},
                "fk": {"old": 1, "new": 2},
                "m2m": {"old": [1], "new": [2]},
                "rel": {"old": "r1", "new": "r2"},
                "title": {"old": "Old", "new": "New"},
                "user_email": {"old": "old@x", "new": "new@x"},
                "unknown_key": {"old": "u1", "new": "u2"},
            }
        },
    )

    result = log_mod.resolve_log_changes(activitylog)

    assert "ignored" not in result
    assert result["question-1"]["question"] is question_obj
    assert result["question-1"]["label"] == "What is your role?"
    assert "label" not in result["question-99"]
    assert result["locales"]["choices"] == {
        "en": "English (en)",
        "de": "Deutsch (de)",
    }
    assert result["other_form"]["label"] == "Other Form"
    assert result["settings.mail_from"]["label"] == "Mail from"
    assert result["fk"]["old_display"] == "fk:1"
    assert result["fk"]["new_display"] == "fk:2"
    assert result["m2m"]["old_display"] == "m2m:[1]"
    assert result["m2m"]["new_display"] == "m2m:[2]"
    assert result["rel"]["label"] == "Related items"
    assert result["title"]["label"] == "Title"
    assert result["user_email"]["label"] == log_mod.EXTRA_CHANGE_LABELS["user_email"]
    assert result["unknown_key"]["label"] == "Unknown_key"

    # Also cover question-* when activitylog.event is None
    al_no_event = SimpleNamespace(
        content_object=DummyObj(),
        event=None,
        data={"changes": {"question-1": {"old": "a", "new": "b"}}},
    )
    assert log_mod.resolve_log_changes(al_no_event) == {
        "question-1": {"old": "a", "new": "b"}
    }
