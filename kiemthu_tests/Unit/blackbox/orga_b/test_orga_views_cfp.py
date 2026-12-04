import json
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django import forms
from django.contrib import messages
from django.contrib.messages import get_messages
from django.contrib.messages.storage.cookie import CookieStorage
from django.http import Http404, HttpResponse
from django.test import RequestFactory
from django.urls import reverse
from i18nfield.strings import LazyI18nString

from pretalx.common.models import ActivityLog
from pretalx.common.text.phrases import phrases
from pretalx.common.views.generic import FormSignalMixin
from pretalx.orga.forms.cfp import CfPSettingsForm
from pretalx.orga.views.cfp import (
    AccessCodeView,
    CfPEditorMixin,
    QuestionView,
    get_field_label,
)
from pretalx.submission.enums import QuestionTarget
from pretalx.event.models import Event
from pretalx.submission.models import CfP, Question, Submission
from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SubmissionFactory,
    SubmitterAccessCodeFactory,
)
from tests.utils import SimpleSession, make_orga_user, make_request, make_view

PATCH = "pretalx.orga.views.cfp."
_rf = RequestFactory()


def _orga(event):
    return make_orga_user(event, can_change_event_settings=True, can_change_submissions=True)


def _req(event, user, method="get", path="/", data=None):
    request = getattr(_rf, method)(path, data or {})
    request.event, request.user, request.session = event, user, SimpleSession()
    request._messages = CookieStorage(request)
    return request


def _crud(view_cls, url_name, action, request, **kwargs):
    view = view_cls.as_view(action=action, url_name=url_name, namespace="orga")
    return view(request, event=request.event.slug, **kwargs)


def _msgs(response, level=None):
    return [str(m) for m in get_messages(response.wsgi_request) if level is None or m.level == level]


# ---------- CfPTextDetail.form_valid ----------

SETTINGS = {"settings-submission_public_review": "on", "settings-speakers_can_edit_submissions": "on"}


def _cfp_post(client, event, text, extra=None):
    data = {"text_0": text, "headline_0": "", "count_length_in": "chars", "show_deadline": "on", **SETTINGS}
    data.update(extra or {})
    return client.post(reverse("orga:cfp.text.view", kwargs={"event": event.slug}), data=data)


@pytest.fixture
def cfp_ctx(client):
    event = EventFactory()
    event.cfp.text = "Old"
    event.cfp.save()
    client.force_login(_orga(event))
    return client, event


def _logs(event):
    return set(ActivityLog.objects.filter(event=event).values_list("action_type", flat=True))


@pytest.mark.django_db
def test_U369_BB_01(cfp_ctx):
    client, event = cfp_ctx
    response = _cfp_post(client, event, "New", {"settings-mail_on_new_submission": "on"})
    event = Event.objects.get(pk=event.pk)
    assert str(phrases.base.saved) in _msgs(response, messages.SUCCESS)
    assert str(CfP.objects.get(event=event).text) == "New"
    assert event.mail_settings["mail_on_new_submission"] is True
    assert {"pretalx.cfp.update", "pretalx.event.update"} <= _logs(event)
    log = ActivityLog.objects.get(action_type="pretalx.cfp.update", event=event)
    assert log.data
    assert response.status_code == 302


@pytest.mark.django_db
def test_U369_BB_02(cfp_ctx):
    client, event = cfp_ctx
    before = ActivityLog.objects.count()
    response = _cfp_post(client, event, "Old")
    assert str(phrases.base.saved) in _msgs(response, messages.SUCCESS)
    assert response.status_code == 302
    assert ActivityLog.objects.count() == before


@pytest.mark.django_db
def test_U369_BB_03(cfp_ctx, mocker):
    client, event = cfp_ctx
    mocker.patch.object(CfPSettingsForm, "is_valid", return_value=False)
    response = _cfp_post(client, event, "New", {"settings-mail_on_new_submission": "on"})
    event.cfp.refresh_from_db()
    assert str(phrases.base.error_saving_changes) in _msgs(response, messages.ERROR)
    assert response.status_code == 200
    assert str(event.cfp.text) == "Old"
    assert _msgs(response, messages.SUCCESS) == []


# ---------- QuestionView.target_tables ----------


def _tables(event):
    request = make_request(event, user=_orga(event))
    view = make_view(QuestionView, request)
    view.action = "list"
    tables = view.target_tables
    return {k: [row.record for row in t.rows] for k, t in tables.items()}


@pytest.mark.django_db
def test_U370_BB_01():
    event = EventFactory()
    q1 = QuestionFactory(event=event, target="submission")
    q2 = QuestionFactory(event=event, target="speaker")
    QuestionFactory(event=event, target="reviewer")
    tables = _tables(event)
    assert list(tables) == ["sessions", "speakers"]
    assert tables["sessions"] == [q1] and tables["speakers"] == [q2]


@pytest.mark.django_db
def test_U370_BB_02():
    tables = _tables(EventFactory())
    assert set(tables) == {"sessions", "speakers"}
    assert tables["sessions"] == [] and tables["speakers"] == []


@pytest.mark.django_db
def test_U370_BB_03():
    event = EventFactory()
    q2 = QuestionFactory(event=event, target="speaker")
    assert _tables(event)["speakers"] == [q2]


@pytest.mark.django_db
def test_U370_BB_04():
    event = EventFactory()
    QuestionFactory(event=event, target="submission")
    tables = _tables(event)
    assert tables["speakers"] == [] and len(tables["sessions"]) == 1


# ---------- QuestionView.order_handler ----------


def _order(event, mocker, target, order=None, user=None):
    reorder = mocker.patch(PATCH + "reorder_questions")
    user = user or _orga(event)
    data = {} if order is None else {"order": order}
    request = _req(event, user, "post", f"/?target={target}", data)
    return lambda: _crud(QuestionView, "cfp.questions", "list", request), reorder, user


@pytest.mark.django_db
@pytest.mark.parametrize(
    "target, order, positions",
    [
        ("sessions", "9,5,3", [(0, 9), (1, 5), (2, 3)]),
        ("sessions", "7", [(0, 7)]),
    ],
    ids=["U214-BB-01", "U214-BB-06"],
)
def test_order_handler_reorders(mocker, target, order, positions):
    event = EventFactory()
    call, reorder, user = _order(event, mocker, target, order)
    response = call()
    reorder.assert_called_once_with(
        event, target=QuestionTarget.SUBMISSION, ordered_positions=positions, person=user
    )
    assert response.status_code == 200


@pytest.mark.django_db
@pytest.mark.parametrize("order", [None, ""], ids=["U214-BB-02", "U214-BB-07"])
def test_order_handler_no_order(mocker, order):
    event = EventFactory()
    call, reorder, __ = _order(event, mocker, "speakers", order)
    assert call().status_code == 200
    reorder.assert_not_called()


@pytest.mark.django_db
def test_U214_BB_03(mocker):
    event = EventFactory()
    denied = mocker.spy(QuestionView, "permission_denied")
    viewer = make_orga_user(event)
    call, reorder, __ = _order(event, mocker, "sessions", "1,2", user=viewer)
    with pytest.raises(Http404):
        call()
    denied.assert_called_once()
    reorder.assert_not_called()


@pytest.mark.django_db
def test_U214_BB_04(mocker):
    event = EventFactory()
    call, reorder, __ = _order(event, mocker, "reviews", "1")
    with pytest.raises(Http404):
        call()


@pytest.mark.django_db
@pytest.mark.parametrize("order", ["1,a,3", "1,2,"], ids=["U214-BB-05", "U214-BB-08"])
def test_order_handler_invalid(mocker, order):
    event = EventFactory()
    call, reorder, __ = _order(event, mocker, "sessions", order)
    response = call()
    assert response.status_code == 400
    assert response.content == b"Invalid order parameter"
    reorder.assert_not_called()


# ---------- QuestionView.get_generic_title ----------


def _title_view(action):
    view = QuestionView()
    view.action = action
    return view


def test_U289_BB_01():
    q = Question(question="Shirt size")
    expected = f"Custom field {phrases.base.quotation_open}Shirt size{phrases.base.quotation_close}"
    assert str(_title_view("create").get_generic_title(instance=q)) == expected


@pytest.mark.parametrize(
    "action, expected",
    [("list", "Custom fields"), ("create", "New custom field")],
    ids=["U289-BB-02", "U289-BB-03"],
)
def test_question_generic_title(action, expected):
    assert str(_title_view(action).get_generic_title()) == expected


# ---------- QuestionView.base_search_url ----------


def _search_url(event, question, query=""):
    view = make_view(QuestionView, make_request(event, path="/" + query))
    view.object = question
    return view.base_search_url


@pytest.mark.django_db
@pytest.mark.parametrize(
    "query, middle",
    [
        ("?role=accepted&track=3&submission_type=4", "state=accepted&state=confirmed&track=3&submission_type=4&"),
        ("?role=confirmed", "state=confirmed&"),
        ("?role=foo", ""),
    ],
    ids=["U098-BB-01", "U098-BB-02", "U098-BB-03"],
)
def test_base_search_url_submission(query, middle):
    event = EventFactory(slug="demo")
    q = QuestionFactory(event=event, target="submission")
    assert _search_url(event, q, query) == f"/orga/event/demo/submissions/?{middle}question_{q.id}="


@pytest.mark.django_db
def test_U098_BB_04():
    event = EventFactory(slug="demo")
    q = QuestionFactory(event=event, target="speaker")
    assert _search_url(event, q, "?role=accepted&track=3") == f"/orga/event/demo/speakers/?question_{q.id}="


@pytest.mark.django_db
def test_U098_BB_05():
    assert _search_url(EventFactory(), None) is None


@pytest.mark.django_db
def test_U098_BB_06():
    event = EventFactory()
    assert _search_url(event, QuestionFactory(event=event, target="reviewer")) is None


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không encode tham số GET khi ghép URL", strict=True)
def test_U098_BB_07():
    event = EventFactory(slug="demo")
    q = QuestionFactory(event=event, target="submission")
    url = _search_url(event, q, "?track=1%26state%3Drejected")
    assert "track=1%26state%3Drejected" in url


# ---------- QuestionView.get_context_data ----------


def _question_ctx(event, user, action, question=None):
    request = _req(event, user)
    kwargs = {"pk": question.pk} if question else {}
    return _crud(QuestionView, "cfp.questions", action, request, **kwargs).context_data


@pytest.mark.django_db
def test_U169_BB_01():
    event = EventFactory()
    ctx = _question_ctx(event, _orga(event), "list")
    assert {k: str(v) for k, v in ctx["tablist"].items()} == {"sessions": "Sessions", "speakers": "Speakers"}
    assert len(ctx["tables"]) == 2
    assert "create_url" in ctx
    assert "formset" not in ctx and "grouped_answers_json" not in ctx


@pytest.mark.django_db
def test_U169_BB_02():
    event = EventFactory()
    ctx = _question_ctx(event, make_orga_user(event), "list")
    assert "tablist" in ctx and "tables" in ctx
    assert "create_url" not in ctx


def _answered_question(event, n):
    q = QuestionFactory(event=event, target="submission")
    for i in range(n):
        AnswerFactory(question=q, submission=SubmissionFactory(event=event), answer=f"A{i}")
    return q


@pytest.mark.django_db
def test_U169_BB_03():
    event = EventFactory()
    ctx = _question_ctx(event, _orga(event), "detail", _answered_question(event, 2))
    assert "grouped_answers" in ctx
    assert json.loads(ctx["grouped_answers_json"]) == json.loads(json.dumps(list(ctx["grouped_answers"]), default=str))
    assert {"base_search_url", "filterset", "filter_table_name"} <= set(ctx)
    assert "tablist" not in ctx


@pytest.mark.django_db
def test_U169_BB_04():
    event = EventFactory()
    ctx = _question_ctx(event, _orga(event), "update", _answered_question(event, 1))
    assert "formset" in ctx and "grouped_answers_json" in ctx
    assert "base_search_url" not in ctx


@pytest.mark.django_db
def test_U169_BB_05():
    event = EventFactory()
    ctx = _question_ctx(event, _orga(event), "detail", _answered_question(event, 0))
    assert ctx["grouped_answers_json"] == "[]"


@pytest.mark.django_db
def test_U169_BB_06():
    event = EventFactory()
    ctx = _question_ctx(event, _orga(event), "detail", _answered_question(event, 1))
    assert len(json.loads(ctx["grouped_answers_json"])) == 1


# ---------- QuestionView.form_valid ----------


def _fake_super(self, form, **kwargs):
    form.instance.save()
    self.object = form.instance
    return HttpResponse("ok")


def _opt(changed, pk, delete):
    option = MagicMock()
    option.has_changed.return_value = changed
    option.instance.pk = pk
    option.__getitem__.return_value.value.return_value = delete
    return option


def _qform_valid(mocker, event, instance, cleaned, options=(), formset_valid=True, action="create"):
    mocker.patch.object(FormSignalMixin, "form_valid", new=_fake_super)
    msgs = mocker.patch(PATCH + "messages")
    related = mocker.patch(PATCH + "save_related_formset")
    view = make_view(QuestionView, make_request(event, user=_orga(event)))
    view.action, view.object = action, (None if instance._state.adding else instance)
    formset = MagicMock()
    formset.__iter__.return_value = iter(list(options))
    formset.is_valid.return_value = formset_valid
    view.__dict__["formset"] = formset
    view.form_invalid = MagicMock(return_value=HttpResponse(status=200))
    response = view.form_valid(SimpleNamespace(instance=instance, cleaned_data=cleaned))
    return view, response, msgs, related, formset


def _qlogs(question, suffix):
    if not question.pk:
        return ActivityLog.objects.none()
    return ActivityLog.objects.filter(object_id=question.pk, action_type__endswith=suffix)


ERR = "You cannot change the options and upload an option file at the same time."


@pytest.mark.django_db
def test_U064_BB_01(mocker):
    event = EventFactory()
    q = Question(target="submission", variant="text", question="Q")
    __, response, __, related, formset = _qform_valid(mocker, event, q, {"variant": "text"})
    assert q.pk and q.event == event
    formset.is_valid.assert_not_called()
    related.assert_not_called()
    assert _qlogs(q, ".create").exists()
    assert response.content == b"ok"


@pytest.mark.django_db
def test_U064_BB_02(mocker):
    event = EventFactory()
    q = QuestionFactory(event=event, question="Old", variant="choices")
    q.question = "New"
    view, __, __, related, formset = _qform_valid(
        mocker, event, q, {"variant": "choices", "options": None},
        options=[_opt(True, None, False), _opt(True, None, False)], action="update",
    )
    related.assert_called_once_with(formset, parent=q, fk_field="question")
    log = _qlogs(q, ".update").get()
    assert "Old" in json.dumps(log.data, default=str) and "New" in json.dumps(log.data, default=str)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "variant, options",
    [("multiple_choice", []), ("multiple_choice", [_opt(True, None, True)])],
    ids=["U064-BB-03", "U064-BB-07"],
)
def test_question_form_valid_file_ok(mocker, variant, options):
    event = EventFactory()
    q = Question(target="submission", variant=variant, question="Q")
    __, __, msgs, related, __ = _qform_valid(mocker, event, q, {"variant": variant, "options": ["a", "b"]}, options=options)
    msgs.error.assert_not_called()
    assert q.pk
    related.assert_not_called()
    assert _qlogs(q, ".create").exists()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "options",
    [[_opt(True, 4, True), _opt(True, None, False)], [_opt(True, None, False)]],
    ids=["U064-BB-04", "U064-BB-06"],
)
def test_question_form_valid_conflict(mocker, options):
    event = EventFactory()
    q = Question(target="submission", variant="choices", question="Q")
    view, response, msgs, __, __ = _qform_valid(mocker, event, q, {"variant": "choices", "options": ["a"]}, options=options)
    assert str(msgs.error.call_args.args[1]) == ERR
    view.form_invalid.assert_called_once()
    assert response.status_code == 200
    assert q.pk is None


@pytest.mark.django_db
def test_U064_BB_05(mocker):
    event = EventFactory()
    q = Question(target="submission", variant="choices", question="Q")
    view, __, __, related, __ = _qform_valid(
        mocker, event, q, {"variant": "choices", "options": None},
        options=[_opt(True, None, False)], formset_valid=False,
    )
    view.form_invalid.assert_called_once()
    assert q.pk is None
    related.assert_not_called()
    assert not ActivityLog.objects.filter(action_type__startswith="pretalx.question").exists()


# ---------- AccessCodeView.get_context_data ----------


# AccessCodeView.detail_is_update=True: trang "chi tiết" thực tế là action "update" (xem SAI_BANG_B.md)
def _ac_ctx(event, action, code=None):
    request = _req(event, _orga(event))
    kwargs = {"code": code.code} if code else {}
    return _crud(AccessCodeView, "cfp.access_code", action, request, **kwargs).context_data


@pytest.mark.django_db
def test_U371_BB_01():
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event)
    s1 = SubmissionFactory(event=event, access_code=ac, state="submitted")
    s3 = SubmissionFactory(event=event, access_code=ac, state="submitted")
    assert {s1, s3} <= set(_ac_ctx(event, "update", ac)["submissions"])


@pytest.mark.django_db
def test_U371_BB_02():
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event)
    SubmissionFactory(event=event, access_code=ac, state="draft")
    ctx = _ac_ctx(event, "update", ac)
    assert "submissions" in ctx and list(ctx["submissions"]) == []


@pytest.mark.django_db
def test_U371_BB_03():
    event = EventFactory()
    assert "submissions" not in _ac_ctx(event, "list")


@pytest.mark.django_db
def test_U371_BB_04():
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event)
    assert list(_ac_ctx(event, "update", ac)["submissions"]) == []


@pytest.mark.django_db
def test_U371_BB_05():
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event)
    s1 = SubmissionFactory(event=event, access_code=ac, state="submitted")
    assert list(_ac_ctx(event, "update", ac)["submissions"]) == [s1]


# ---------- get_field_label ----------


@pytest.mark.parametrize(
    "key, expected",
    [
        ("title", "Title"),
        ("abstract", Submission._meta.get_field("abstract").verbose_name),
        ("foo_bar_baz", "Foo Bar Baz"),
        ("", ""),
    ],
    ids=["U248-BB-01", "U248-BB-02", "U248-BB-03", "U248-BB-04"],
)
def test_get_field_label(key, expected):
    assert str(get_field_label(key, Submission)) == str(expected)


# ---------- CfPEditorMixin._get_ordered_field_keys ----------


@pytest.mark.parametrize(
    "config, step_fields, required, expected",
    [
        ([{"key": "b"}], ["title", "b", "c"], {"title"}, ["title", "b", "c"]),
        ([{"key": "b"}, {"key": "a"}], ["a", "b", "c"], None, ["b", "a", "c"]),
        (None, ("a", "b"), None, ["a", "b"]),
        ([{"label": "x"}, {"key": ""}, {"key": "a"}], ["a"], None, ["a"]),
        ([], ["a", "b"], None, ["a", "b"]),
        ([{"key": "a"}], ["a", "b"], None, ["a", "b"]),
        pytest.param(
            [{"key": "c"}], ["x", "y", "c"], {"x", "y"}, ["x", "y", "c"],
            marks=pytest.mark.xfail(reason="NGHI LỖI: thứ tự field bắt buộc bị đảo do insert(0)", strict=True),
        ),
    ],
    ids=["U143-BB-01", "U143-BB-02", "U143-BB-03", "U143-BB-04", "U143-BB-05", "U143-BB-06", "U143-BB-07"],
)
def test_ordered_field_keys(config, step_fields, required, expected):
    result = CfPEditorMixin()._get_ordered_field_keys(config, step_fields, always_required=required)
    assert result == expected and isinstance(result, list)


# ---------- CfPEditorMixin._build_field_data ----------


class _PreviewForm(forms.Form):
    title = forms.CharField()

    def __init__(self):
        super().__init__()
        self.default_values = {"title": "x"}


STEP = SimpleNamespace(label_model=Submission)


def _builder(event, cfp_fields, auto_hidden=None):
    event.cfp.fields = cfp_fields
    mixin = CfPEditorMixin()
    mixin.request = SimpleNamespace(event=event)
    mixin.__dict__["auto_field_states"] = (auto_hidden or {}, set())
    return mixin


@pytest.mark.django_db
def test_U042_BB_01():
    event = EventFactory()
    mixin = _builder(event, {"title": {"visibility": "required", "min_length": 10, "max_length": 200}})
    form = _PreviewForm()
    config = [{"key": "title", "label": {"en": "My title"}, "help_text": {"en": "**Note**"}}]
    data = mixin._build_field_data("title", config, STEP, form, set())
    assert data["required"] is True
    assert isinstance(data["label"], LazyI18nString) and str(data["label"]) == "My title"
    assert form["title"].label == data["label"]
    assert isinstance(data["help_text"], LazyI18nString)
    assert "<strong>Note</strong>" in str(data["form_field"].help_text)
    assert (data["min_length"], data["max_length"], data["max"]) == (10, 200, None)
    assert data["default_value"] == "x"
    assert data["is_question"] is False and data["is_auto_required"] is False
    assert data["auto_hidden_reason"] is None


@pytest.mark.django_db
def test_U042_BB_02():
    event = EventFactory()
    mixin = _builder(event, {"abstract": {"visibility": "optional"}})
    data = mixin._build_field_data("abstract", [{"key": "abstract", "label": "Short summary"}], STEP, _PreviewForm(), set())
    assert data["required"] is False and data["label"] == "Short summary"
    assert data["form_field"] is None
    assert (data["min_length"], data["max_length"], data["max"]) == (None, None, None)


@pytest.mark.django_db
def test_U042_BB_03():
    event = EventFactory()
    mixin = _builder(event, {"abstract": {"visibility": "do_not_ask"}})
    data = mixin._build_field_data("abstract", [{"key": "abstract", "label": ""}], STEP, None, {"abstract"})
    assert data["required"] is True and data["is_auto_required"] is True
    assert data["label"] == get_field_label("abstract", Submission)
    assert data["form_field"] is None and data["default_value"] is None


@pytest.mark.django_db
def test_U042_BB_04():
    event = EventFactory()
    mixin = _builder(event, {"abstract": {"visibility": "do_not_ask"}}, {"abstract": "Hidden by track"})
    data = mixin._build_field_data("abstract", [], STEP, _PreviewForm(), set())
    assert data["required"] is None
    assert data["auto_hidden_reason"] == "Hidden by track" and data["is_auto_required"] is False


@pytest.mark.django_db
@pytest.mark.parametrize(
    "key, cfp_fields",
    [("abstract", {"abstract": {"visibility": "do_not_ask"}}), ("zzz", {})],
    ids=["U042-BB-05", "U042-BB-06"],
)
def test_build_field_data_hidden(key, cfp_fields):
    mixin = _builder(EventFactory(), cfp_fields)
    assert mixin._build_field_data(key, [], STEP, _PreviewForm(), set()) is None
