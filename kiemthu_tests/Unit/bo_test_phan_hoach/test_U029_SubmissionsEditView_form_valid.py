# U029 (SubmissionsEditView.form_valid) — Bộ test Phân hoạch
import pytest
from django.db.models.fields.files import FieldFile
from django.http import HttpResponse
from django.test import RequestFactory
from django.urls import reverse
from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import (
    DeleteAccountView,
    ProfileView,
    SubmissionConfirmView,
    SubmissionsEditView,
)
from pretalx.common.text.phrases import phrases
from pretalx.person.interfaces.forms import SpeakerProfileForm
from pretalx.person.models import SpeakerProfile
from pretalx.submission.models import Submission, SubmissionStates
from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmitterAccessCodeFactory,
    UserFactory,
)
from tests.utils import make_view


RF = RequestFactory()

PW = "Correct1!"

class _Session(dict):
    session_key = "sk"

    def cycle_key(self):
        pass

    def flush(self):
        self.clear()

def _request(event, user, method="get", data=None, path="/"):
    request = getattr(RF, method)(path, data or {})
    request.event = event
    request.user = user
    request.session = _Session()
    return request

@pytest.fixture
def msgs(mocker):
    return mocker.patch.object(user_views, "messages")

@pytest.fixture
def speaker():
    return SpeakerFactory(user=UserFactory(email="a@x.org", password=PW), name="Old")

def _profile_view(speaker, data=None):
    method = "post" if data is not None else "get"
    request = _request(speaker.event, speaker.user, method, data)
    return make_view(ProfileView, request, event=speaker.event.slug), request

def _user_url(event):
    return reverse("cfp:event.user.view", kwargs={"event": event.slug})

def _login_data(**kw):
    return {"form": "login", "email": "a@x.org", "old_password": "", "password": "",
            "password_repeat": "", "contact_email": ""} | kw

def _confirm(submission, user):
    request = _request(submission.event, user, path="/confirm/")
    return SubmissionConfirmView.as_view()(
        request, event=submission.event.slug, code=submission.code
    )

def _edit_view(sub, user, extra=None, overrides=None):
    get_view = make_view(SubmissionsEditView, _request(sub.event, user), code=sub.code)
    form = get_view.get_form()
    data = {}
    for bf in form:
        value = bf.value()
        if value is None or bf.field.disabled or isinstance(value, FieldFile):
            continue
        data[bf.name] = value
    data |= overrides or {}
    data |= extra or {}
    request = _request(sub.event, user, "post", data)
    view = make_view(SubmissionsEditView, request, code=sub.code)
    view.args = ()
    form = view.get_form()
    assert form.is_valid(), form.errors
    assert view.qform.is_valid()
    return view, form, request

def _sub(state="submitted", resources=False, **kw):
    event = EventFactory()
    if resources:
        event.cfp.fields["resources"] = {"visibility": "optional"}
        event.cfp.save()
    profile = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state=state, abstract="abs", **kw)
    sub.speakers.add(profile)
    return sub, profile.user

MGMT = {"resource-TOTAL_FORMS": "0", "resource-INITIAL_FORMS": "0"}


@pytest.mark.django_db
def test_U029_BB_01(msgs, mocker):
    sub, user = _sub(resources=True)
    apply = mocker.patch.object(user_views, "apply_field_changes")
    log = mocker.spy(Submission, "log_action")
    view, form, request = _edit_view(sub, user, MGMT, {"title": "Brand new"})
    resp = view.form_valid(form)
    apply.assert_called_once_with(form.instance, ["title"])
    assert log.call_args.args[1] == "pretalx.submission.update"
    assert {"old_data", "new_data"} <= set(log.call_args.kwargs)
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == sub.urls.user_base


@pytest.mark.django_db
def test_U029_BB_02(msgs, mocker):
    sub, user = _sub()
    log = mocker.spy(Submission, "log_action")
    view, form, request = _edit_view(sub, user)
    resp = view.form_valid(form)
    log.assert_not_called()
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == sub.urls.user_base


@pytest.mark.django_db
@pytest.mark.parametrize("with_code", [True, False], ids=["U029-BB-03", "U029-BB-04"])
def test_dedraft_redirect(with_code, msgs):
    sub, user = _sub(state=SubmissionStates.DRAFT, code="ABC")
    if with_code:
        sub.access_code = SubmitterAccessCodeFactory(event=sub.event, code="K1")
        sub.save()
    view, form, _ = _edit_view(sub, user, {"action": "dedraft"})
    resp = view.form_valid(form)
    url = reverse("cfp:event.cfp.restart", kwargs={"event": sub.event.slug, "code": "ABC"})
    assert resp.url == (url + "?access_code=K1" if with_code else url)


@pytest.mark.django_db
def test_U029_BB_05(msgs):
    sub, user = _sub(state=SubmissionStates.DRAFT)
    sub.event.cfp.settings["submission_limit"] = 1
    sub.event.cfp.save()
    SubmissionFactory(event=sub.event, state="submitted").speakers.add(
        user.get_speaker(sub.event)
    )
    view, form, request = _edit_view(sub, user, {"action": "dedraft"})
    resp = view.form_valid(form)
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    msgs.error.assert_called_once_with(
        request, phrases.cfp.submission_limit_reached % {"limit": 1}
    )
    assert resp.url == sub.urls.user_base


@pytest.mark.django_db
def test_U029_BB_06(msgs, mocker):
    sub, user = _sub(state=SubmissionStates.DRAFT)
    log = mocker.spy(Submission, "log_action")
    view, form, request = _edit_view(sub, user, {"action": "submit"}, {"title": "Draft2"})
    resp = view.form_valid(form)
    assert Submission.all_objects.get(pk=sub.pk).title == "Draft2"
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == sub.urls.user_base
    log.assert_not_called()


@pytest.mark.django_db
def test_U029_BB_07(msgs, mocker):
    sub, user = _sub(resources=True)
    bad = {"resource-TOTAL_FORMS": "1", "resource-INITIAL_FORMS": "0",
           "resource-0-link": "not a url", "resource-0-description": "d"}
    view, form, _ = _edit_view(sub, user, bad, {"title": "Changed"})
    get = mocker.patch.object(SubmissionsEditView, "get", return_value=HttpResponse())
    view.form_valid(form)
    get.assert_called_once()
    assert Submission.all_objects.get(pk=sub.pk).title != "Changed"
    msgs.success.assert_not_called()
