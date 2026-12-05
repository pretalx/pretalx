# U042 (CfPEditorMixin._build_field_data) — Bộ test Hộp trắng (C2)
import json
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db import transaction
from django.http import Http404
from django.test import RequestFactory
from django.utils.translation import gettext_lazy as _
from pretalx.orga.views import cfp as cfp_views
from pretalx.orga.views.cfp import (
    AccessCodeView,
    CfPEditorMixin,
    CfPTextDetail,
    QuestionView,
    get_field_label,
)


pytestmark = pytest.mark.unit

def _base_with_method(cls, method_name):
    return next(base for base in cls.__mro__[1:] if method_name in base.__dict__)

def _make_question_order_view(monkeypatch, *, can_update=True):
    view = QuestionView()
    view.list_target_slugs = ["submission", "speaker"]
    view.__dict__["has_update_permission"] = can_update
    monkeypatch.setattr(view, "permission_denied", lambda: "denied")
    monkeypatch.setattr(view, "list", lambda req, *a, **kw: "list-response")
    return view

class _DummyFormset:
    def __init__(self, forms, valid):
        self._forms = forms
        self._valid = valid

    def __iter__(self):
        return iter(self._forms)

    def is_valid(self):
        return self._valid

def _make_option_form(*, changed=False, pk=None, delete=False):
    class _DummyOptionForm:
        def __init__(self):
            self.instance = SimpleNamespace(pk=pk)

        def has_changed(self):
            return changed

        def __getitem__(self, key):
            return SimpleNamespace(value=lambda: delete)

    return _DummyOptionForm()

def _make_question_form_view(monkeypatch, *, adding=True, cleaned_data=None, formset_valid=True, options_forms=()):
    recorded = {"error": [], "form_invalid": [], "save_formset": [], "log": []}
    event = SimpleNamespace(
        questions=lambda manager=None: SimpleNamespace(
            get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"old": 1})
        )
    )
    view = QuestionView()
    view.request = SimpleNamespace(event=event, user=SimpleNamespace(pk=1))
    view.object = SimpleNamespace(pk=10)
    view.__dict__["formset"] = _DummyFormset(options_forms, formset_valid)
    monkeypatch.setattr(
        cfp_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )
    monkeypatch.setattr(
        view,
        "form_invalid",
        lambda form: recorded["form_invalid"].append(form) or "invalid",
    )
    monkeypatch.setattr(
        _base_with_method(QuestionView, "form_valid"),
        "form_valid",
        lambda self, form, skip_logging=False: "valid-result",
    )
    monkeypatch.setattr(
        cfp_views,
        "save_related_formset",
        lambda fs, parent, fk_field: recorded["save_formset"].append((fs, parent, fk_field)),
    )

    instance = SimpleNamespace(
        pk=None if adding else 10,
        event=None,
        _state=SimpleNamespace(adding=adding),
        get_instance_data=lambda: {"new": 2},
        log_action=lambda action, **kw: recorded["log"].append((action, kw)),
    )
    form = SimpleNamespace(
        instance=instance,
        cleaned_data=cleaned_data or {"variant": "text"},
    )
    return view, form, recorded

class _DummyForm:
    def __init__(self, fields, default_values=None):
        self.fields = fields
        if default_values is not None:
            self.default_values = default_values

    def __getitem__(self, key):
        return self.fields[key]


def test_cfp_editor_mixin_build_field_data_hidden_returns_none(monkeypatch):
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {})
    monkeypatch.setattr(CfPEditorMixin, "auto_hidden", {})
    mixin = CfPEditorMixin()
    mixin.request = SimpleNamespace(event=SimpleNamespace(cfp=SimpleNamespace(fields={})))
    step = SimpleNamespace(label_model=None)

    assert mixin._build_field_data("title", [], step, None, set()) is None


def test_cfp_editor_mixin_build_field_data_auto_required_and_dict_labels(monkeypatch):
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {})
    monkeypatch.setattr(cfp_views, "rich_text", lambda text: f"<p>{text}</p>")
    monkeypatch.setattr(CfPEditorMixin, "auto_hidden", {})
    mixin = CfPEditorMixin()
    mixin.request = SimpleNamespace(event=SimpleNamespace(cfp=SimpleNamespace(fields={})))
    step = SimpleNamespace(label_model=None)

    form_field = SimpleNamespace(label="orig", help_text="orig")
    form = _DummyForm({"title": form_field}, default_values={"title": "def"})
    fields_config = [
        {"key": "title", "label": {"en": "Custom"}, "help_text": {"en": "Help"}}
    ]

    data = mixin._build_field_data("title", fields_config, step, form, {"title"})

    assert data["required"] is True
    assert data["is_auto_required"] is True
    assert data["default_value"] == "def"
    assert str(form_field.label) == "Custom"
    assert form_field.help_text == "<p>Help</p>"


def test_cfp_editor_mixin_build_field_data_auto_hidden_and_plain_form(monkeypatch):
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {})
    monkeypatch.setattr(cfp_views, "get_field_label", lambda k, m: "Fallback Label")
    monkeypatch.setattr(CfPEditorMixin, "auto_hidden", {"notes": "Hidden reason"})
    mixin = CfPEditorMixin()
    mixin.request = SimpleNamespace(event=SimpleNamespace(cfp=SimpleNamespace(fields={})))
    step = SimpleNamespace(label_model="model")

    form_field = SimpleNamespace(label="orig", help_text="orig")
    form = _DummyForm({"notes": form_field})

    data = mixin._build_field_data("notes", [], step, form, set())

    assert data["required"] is None
    assert data["label"] == "Fallback Label"
    assert data["auto_hidden_reason"] == "Hidden reason"
    assert form_field.label == "orig"
    assert form_field.help_text == "orig"

    no_form_data = mixin._build_field_data("notes", [], step, None, set())
    assert no_form_data["form_field"] is None
