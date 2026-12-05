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


def test_question_view_target_tables(monkeypatch):
    view = QuestionView()
    view.list_target_slugs = ["submission", "speaker"]
    monkeypatch.setattr(view, "_build_table", lambda slug: f"table-{slug}")

    assert view.target_tables == {
        "submission": "table-submission",
        "speaker": "table-speaker",
    }


def _make_question_order_view(monkeypatch, *, can_update=True):
    view = QuestionView()
    view.list_target_slugs = ["submission", "speaker"]
    view.__dict__["has_update_permission"] = can_update
    monkeypatch.setattr(view, "permission_denied", lambda: "denied")
    monkeypatch.setattr(view, "list", lambda req, *a, **kw: "list-response")
    return view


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


@pytest.mark.parametrize(
    ("instance", "action", "expected_substr"),
    (
        (SimpleNamespace(question="T-Shirt"), "detail", "T-Shirt"),
        (None, "create", "New custom field"),
        (None, "list", "Custom fields"),
    ),
)
def test_question_view_get_generic_title(instance, action, expected_substr):
    view = QuestionView()
    view.action = action

    title = str(view.get_generic_title(instance))

    assert expected_substr in title


@pytest.mark.parametrize(
    ("obj", "query", "expected"),
    (
        (None, {}, None),
        (SimpleNamespace(id=1, target="reviewer"), {}, None),
        (
            SimpleNamespace(id=5, target="submission"),
            {"role": "accepted", "track": "2", "submission_type": "3"},
            "/orga/subs/?state=accepted&state=confirmed&track=2&submission_type=3&question_5=",
        ),
        (
            SimpleNamespace(id=5, target="submission"),
            {"role": "confirmed"},
            "/orga/subs/?state=confirmed&question_5=",
        ),
        (
            SimpleNamespace(id=5, target="submission"),
            {},
            "/orga/subs/?question_5=",
        ),
        (
            SimpleNamespace(id=7, target="speaker"),
            {},
            "/orga/speakers/?question_7=",
        ),
    ),
)
def test_question_view_base_search_url(obj, query, expected):
    view = QuestionView()
    view.object = obj
    view.request = RequestFactory().get("/orga/cfp/questions/", query)
    view.request.event = SimpleNamespace(
        orga_urls=SimpleNamespace(
            submissions="/orga/subs/", speakers="/orga/speakers/"
        )
    )

    assert view.base_search_url == expected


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


def test_question_view_form_valid_rejects_options_file_and_changed_formset(monkeypatch):
    opt = _make_option_form(changed=True, pk=None, delete=False)
    view, form, recorded = _make_question_form_view(
        monkeypatch,
        cleaned_data={"variant": "choices", "options": "file.txt"},
        options_forms=[opt],
    )

    result = view.form_valid(form)

    assert result == "invalid"
    assert len(recorded["error"]) == 1


def test_question_view_form_valid_rejects_invalid_formset(monkeypatch):
    opt = _make_option_form(changed=True, pk=None, delete=True)
    view, form, recorded = _make_question_form_view(
        monkeypatch,
        cleaned_data={"variant": "multiple_choice", "options": None},
        formset_valid=False,
        options_forms=[opt],
    )

    result = view.form_valid(form)

    assert result == "invalid"
    assert recorded["error"] == []


def test_question_view_form_valid_creates_and_saves_options(monkeypatch):
    view, form, recorded = _make_question_form_view(
        monkeypatch,
        adding=True,
        cleaned_data={"variant": "choices", "options": None},
        formset_valid=True,
    )

    result = view.form_valid(form)

    assert result == "valid-result"
    assert len(recorded["save_formset"]) == 1
    assert recorded["log"][0][0] == ".create"


def test_question_view_form_valid_updates_without_saving_options(monkeypatch):
    opt = _make_option_form(changed=False, pk=1, delete=False)
    view, form, recorded = _make_question_form_view(
        monkeypatch,
        adding=False,
        cleaned_data={"variant": "choices", "options": "file.txt"},
        options_forms=[opt],
    )

    result = view.form_valid(form)

    assert result == "valid-result"
    assert recorded["save_formset"] == []
    assert recorded["log"][0][0] == ".update"
    assert recorded["log"][0][1]["old_data"] == {"old": 1}


def test_question_view_form_valid_non_choice_variant(monkeypatch):
    view, form, recorded = _make_question_form_view(
        monkeypatch, adding=True, cleaned_data={"variant": "text"}
    )

    result = view.form_valid(form)

    assert result == "valid-result"
    assert recorded["save_formset"] == []


@pytest.mark.parametrize("action", ("detail", "update", "list"))
def test_access_code_view_get_context_data(monkeypatch, action):
    monkeypatch.setattr(
        _base_with_method(AccessCodeView, "get_context_data"),
        "get_context_data",
        lambda self, **kwargs: {},
    )
    qs = SimpleNamespace(
        exclude=lambda **kw: SimpleNamespace(with_sorted_speakers=lambda: ["sub1"])
    )
    view = AccessCodeView()
    view.action = action
    view.object = SimpleNamespace(submissions=SimpleNamespace(all=lambda: qs))

    ctx = view.get_context_data()

    if action in ("detail", "update"):
        assert ctx["submissions"] == ["sub1"]
    else:
        assert "submissions" not in ctx


def test_get_field_label_branches(monkeypatch):
    monkeypatch.setattr(cfp_views, "cfp_field_labels", lambda: {"title": "Talk Title"})

    class DummyMeta:
        @staticmethod
        def get_field(key):
            if key != "duration":
                raise FieldDoesNotExist
            return SimpleNamespace(verbose_name="Duration Verbose")

    model = SimpleNamespace(_meta=DummyMeta)

    assert get_field_label("title", model) == "Talk Title"
    assert get_field_label("duration", model) == "Duration Verbose"
    assert get_field_label("custom_field_name", model) == "Custom Field Name"


def test_cfp_editor_mixin_get_ordered_field_keys():
    mixin = CfPEditorMixin()

    assert mixin._get_ordered_field_keys([], ["a", "b"]) == ["a", "b"]

    ordered = mixin._get_ordered_field_keys(
        [{"key": "b"}, {}],
        ["a", "b", "c"],
        always_required={"a"},
    )
    assert ordered == ["a", "b", "c"]


def test_cfp_editor_mixin_build_field_data_hidden_returns_none(monkeypatch):
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {})
    monkeypatch.setattr(CfPEditorMixin, "auto_hidden", {})
    mixin = CfPEditorMixin()
    mixin.request = SimpleNamespace(event=SimpleNamespace(cfp=SimpleNamespace(fields={})))
    step = SimpleNamespace(label_model=None)

    assert mixin._build_field_data("title", [], step, None, set()) is None


class _DummyForm:
    def __init__(self, fields, default_values=None):
        self.fields = fields
        if default_values is not None:
            self.default_values = default_values

    def __getitem__(self, key):
        return self.fields[key]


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
