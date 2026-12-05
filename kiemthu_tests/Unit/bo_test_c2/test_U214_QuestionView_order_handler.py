# U214 (QuestionView.order_handler) — Bộ test Hộp trắng (C2)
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


def test_question_view_order_handler_permission_denied(monkeypatch):
    view = _make_question_order_view(monkeypatch, can_update=False)
    request = RequestFactory().post("/orga/cfp/questions/?target=submission")

    assert view.order_handler(request) == "denied"


def test_question_view_order_handler_invalid_target_raises_404(monkeypatch):
    view = _make_question_order_view(monkeypatch)
    request = RequestFactory().post("/orga/cfp/questions/?target=unknown")

    with pytest.raises(Http404):
        view.order_handler(request)


def test_question_view_order_handler_without_order_returns_list(monkeypatch):
    view = _make_question_order_view(monkeypatch)
    request = RequestFactory().post("/orga/cfp/questions/?target=submission")

    assert view.order_handler(request) == "list-response"


def test_question_view_order_handler_invalid_order_returns_400(monkeypatch):
    view = _make_question_order_view(monkeypatch)
    monkeypatch.setattr(cfp_views, "parse_dragsort_order", lambda order: None)
    request = RequestFactory().post(
        "/orga/cfp/questions/?target=submission", {"order": "bad"}
    )

    response = view.order_handler(request)

    assert response.status_code == 400
    assert response.content == b"Invalid order parameter"


def test_question_view_order_handler_reorders_and_returns_list(monkeypatch):
    view = _make_question_order_view(monkeypatch)
    reordered = []
    monkeypatch.setattr(cfp_views, "parse_dragsort_order", lambda order: [2, 1])
    monkeypatch.setattr(
        cfp_views,
        "reorder_questions",
        lambda event, target, ordered_positions, person: reordered.append(
            (event, target, ordered_positions, person)
        ),
    )
    request = RequestFactory().post(
        "/orga/cfp/questions/?target=submission", {"order": "2,1"}
    )
    request.event = SimpleNamespace(slug="conf")
    request.user = SimpleNamespace(pk=1)

    result = view.order_handler(request)

    assert result == "list-response"
    assert len(reordered) == 1
    assert reordered[0][2] == [2, 1]
