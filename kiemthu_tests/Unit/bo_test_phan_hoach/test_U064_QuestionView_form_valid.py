# U064 (QuestionView.form_valid) — Bộ test Phân hoạch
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
from tests.factories import EventFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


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

def _tables(event):
    request = make_request(event, user=_orga(event))
    view = make_view(QuestionView, request)
    view.action = "list"
    tables = view.target_tables
    return {k: [row.record for row in t.rows] for k, t in tables.items()}

def _order(event, mocker, target, order=None, user=None):
    reorder = mocker.patch(PATCH + "reorder_questions")
    user = user or _orga(event)
    data = {} if order is None else {"order": order}
    request = _req(event, user, "post", f"/?target={target}", data)
    return lambda: _crud(QuestionView, "cfp.questions", "list", request), reorder, user

def _title_view(action):
    view = QuestionView()
    view.action = action
    return view

def _search_url(event, question, query=""):
    view = make_view(QuestionView, make_request(event, path="/" + query))
    view.object = question
    return view.base_search_url

def _question_ctx(event, user, action, question=None):
    request = _req(event, user)
    kwargs = {"pk": question.pk} if question else {}
    return _crud(QuestionView, "cfp.questions", action, request, **kwargs).context_data

def _answered_question(event, n):
    q = QuestionFactory(event=event, target="submission")
    for i in range(n):
        AnswerFactory(question=q, submission=SubmissionFactory(event=event), answer=f"A{i}")
    return q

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

def _ac_ctx(event, action, code=None):
    request = _req(event, _orga(event))
    kwargs = {"code": code.code} if code else {}
    return _crud(AccessCodeView, "cfp.access_code", action, request, **kwargs).context_data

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
@pytest.mark.parametrize('variant, options', [('multiple_choice', [])], ids=['U064-BB-03'])
def test_question_form_valid_file_ok(mocker, variant, options):
    event = EventFactory()
    q = Question(target="submission", variant=variant, question="Q")
    __, __, msgs, related, __ = _qform_valid(mocker, event, q, {"variant": variant, "options": ["a", "b"]}, options=options)
    msgs.error.assert_not_called()
    assert q.pk
    related.assert_not_called()
    assert _qlogs(q, ".create").exists()


@pytest.mark.django_db
@pytest.mark.parametrize('options', [[_opt(True, 4, True), _opt(True, None, False)]], ids=['U064-BB-04'])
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
