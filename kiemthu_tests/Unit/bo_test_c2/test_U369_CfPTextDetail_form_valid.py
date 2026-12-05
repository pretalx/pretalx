# U369 (CfPTextDetail.form_valid) — Bộ test Hộp trắng (C2)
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


def test_cfp_text_detail_form_valid(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    recorded = {"success": [], "log": [], "sform_save": [], "super": []}
    monkeypatch.setattr(
        cfp_views.messages,
        "success",
        lambda req, msg: recorded["success"].append(str(msg)),
    )
    monkeypatch.setattr(
        cfp_views,
        "log_settings_changes",
        lambda obj, action, person, forms: recorded["log"].append((obj, action))
        or nullcontext(),
    )
    monkeypatch.setattr(
        _base_with_method(CfPTextDetail, "form_valid"),
        "form_valid",
        lambda self, form: recorded["super"].append(form) or "super-result",
    )

    view = CfPTextDetail()
    view.request = SimpleNamespace(
        user=SimpleNamespace(pk=1),
        event=SimpleNamespace(slug="conf"),
    )
    view.object = SimpleNamespace(pk=2)
    view.__dict__["sform"] = SimpleNamespace(
        is_valid=lambda: True,
        save=lambda: recorded["sform_save"].append(True),
    )

    result = view.form_valid("main-form")

    assert result == "super-result"
    assert recorded["sform_save"] == [True]
    assert recorded["super"] == ["main-form"]
    assert len(recorded["success"]) == 1
    assert [a for _, a in recorded["log"]] == [
        "pretalx.cfp.update",
        "pretalx.event.update",
    ]


def test_cfp_text_detail_form_valid_invalid_sform(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    recorded = {"error": [], "invalid": []}
    monkeypatch.setattr(
        cfp_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )

    view = CfPTextDetail()
    view.request = SimpleNamespace(
        user=SimpleNamespace(pk=1),
        event=SimpleNamespace(slug="conf"),
    )
    view.__dict__["sform"] = SimpleNamespace(is_valid=lambda: False)
    monkeypatch.setattr(
        view,
        "form_invalid",
        lambda form: recorded["invalid"].append(form) or "invalid-response",
    )

    result = view.form_valid("main-form")

    assert result == "invalid-response"
    assert recorded["invalid"] == ["main-form"]
    assert len(recorded["error"]) == 1
