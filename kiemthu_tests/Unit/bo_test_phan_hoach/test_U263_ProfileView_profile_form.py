# U263 (ProfileView.profile_form) — Bộ test Phân hoạch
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
def test_U263_BB_01(speaker, mocker):
    event = speaker.event
    event.cfp_flow.update_field_config("profile", "name", label="N")
    fields = event.cfp_flow.get_step_config("profile").get("fields")
    form_cls = mocker.patch.object(user_views, "SpeakerProfileForm")
    view, request = _profile_view(speaker)
    view.profile_form
    kwargs = form_cls.call_args.kwargs
    assert kwargs["data"] is None and kwargs["files"] is None
    assert (kwargs["with_email"], kwargs["read_only"]) == (False, False)
    assert kwargs["event"] == event
    assert kwargs["instance"] == speaker.user.get_speaker(event)
    assert kwargs["field_configuration"] == fields


@pytest.mark.django_db
def test_U263_BB_02(speaker):
    speaker.event.feature_flags["speakers_can_edit_submissions"] = False
    speaker.event.save()
    view, request = _profile_view(speaker, {"form": "profile", "name": "A"})
    form = view.profile_form
    assert isinstance(form, SpeakerProfileForm)
    assert form.is_bound
    assert form.data == request.POST and form.files == request.FILES
    assert form.read_only is True
    assert form.fields["name"].disabled is True
