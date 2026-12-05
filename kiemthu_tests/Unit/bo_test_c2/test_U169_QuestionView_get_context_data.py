# U169 (QuestionView.get_context_data) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize("has_create_permission", (True, False))
def test_question_view_get_context_data_list_without_object(
    monkeypatch, has_create_permission
):
    monkeypatch.setattr(
        _base_with_method(QuestionView, "get_context_data"),
        "get_context_data",
        lambda self, **kwargs: {"form": "f"},
    )
    slug = next(iter(cfp_views.QUESTION_TARGET_LABELS))
    view = QuestionView()
    view.action = "list"
    view.object = None
    view.list_target_slugs = [slug]
    view.__dict__["formset"] = "fs"
    view.__dict__["target_tables"] = {slug: "tbl"}
    view.__dict__["has_create_permission"] = has_create_permission
    monkeypatch.setattr(view, "get_create_url", lambda: "/create/")

    ctx = view.get_context_data()

    assert ctx["formset"] == "fs"
    assert slug in ctx["tablist"]
    assert ctx["tables"] == {slug: "tbl"}
    if has_create_permission:
        assert ctx["create_url"] == "/create/"
    else:
        assert "create_url" not in ctx
    assert "grouped_answers_json" not in ctx


def test_question_view_get_context_data_detail_with_object(monkeypatch):
    monkeypatch.setattr(
        _base_with_method(QuestionView, "get_context_data"),
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(
        cfp_views,
        "question_answer_summary",
        lambda question, talks, speakers: {
            "grouped_answers": [{"answer": _("Yes"), "count": 2}]
        },
    )
    view = QuestionView()
    view.action = "detail"
    view.object = SimpleNamespace(pk=1)
    view.__dict__["has_create_permission"] = False
    view.__dict__["question_scope"] = ("talks", "speakers")
    view.__dict__["base_search_url"] = "/search/"
    view.__dict__["filterset"] = "flt"
    view.__dict__["filter_table_name"] = "tbl"

    ctx = view.get_context_data()

    assert json.loads(ctx["grouped_answers_json"]) == [{"answer": "Yes", "count": 2}]
    assert ctx["base_search_url"] == "/search/"
    assert ctx["filterset"] == "flt"
    assert ctx["filter_table_name"] == "tbl"


def test_question_view_get_context_data_update_with_object_non_detail(monkeypatch):
    monkeypatch.setattr(
        _base_with_method(QuestionView, "get_context_data"),
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(
        cfp_views,
        "question_answer_summary",
        lambda question, talks, speakers: {"grouped_answers": []},
    )
    view = QuestionView()
    view.action = "update"
    view.object = SimpleNamespace(pk=1)
    view.__dict__["question_scope"] = ("talks", "speakers")

    ctx = view.get_context_data()

    assert ctx["grouped_answers_json"] == "[]"
    assert "base_search_url" not in ctx
