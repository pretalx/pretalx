"""V2-016 (ProfileView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): POST form, login_form.email_change_requested, 'contact_email' in changed_data, profile/questions has_changed
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
def test_U069_BB_01(speaker, msgs, mocker):
    cancel = mocker.patch.object(user_views, "cancel_email_change")
    view, request = _profile_view(speaker, {"form": "cancel_email_change"})
    resp = view.post(request)
    cancel.assert_called_once_with(speaker.user)
    msgs.success.assert_called_once_with(request, phrases.base.email_change_cancelled)
    assert resp.url == _user_url(speaker.event)

@pytest.mark.django_db
def test_U069_BB_02(speaker, msgs, mocker):
    mocker.patch("pretalx.person.interfaces.forms.auth.request_email_change")
    log = mocker.spy(SpeakerProfile, "log_action")
    view, request = _profile_view(speaker, _login_data(email="new@x.org", old_password=PW))
    resp = view.post(request)
    msgs.info.assert_called_once()
    assert "new@x.org" in str(msgs.info.call_args.args[1])
    log.assert_not_called()
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(speaker.event)

@pytest.mark.django_db
def test_U069_BB_03(speaker, msgs, mocker):
    log = mocker.spy(SpeakerProfile, "log_action")
    view, request = _profile_view(speaker, _login_data(contact_email="c@x.org"))
    resp = view.post(request)
    msgs.info.assert_not_called()
    log.assert_called_once()
    assert log.call_args.args[1] == "pretalx.user.profile.update"
    assert {"old_data", "new_data"} <= set(log.call_args.kwargs)
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(speaker.event)

@pytest.mark.django_db
def test_U069_BB_04(speaker, msgs, mocker):
    log = mocker.spy(SpeakerProfile, "log_action")
    event = speaker.event
    view, request = _profile_view(
        speaker, {"form": "profile", "name": "New", "biography": "bio"}
    )
    resp = view.post(request)
    assert SpeakerProfile.objects.get(pk=speaker.pk).name == "New"
    assert log.call_args.args[1] == "pretalx.user.profile.update"
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(event)

@pytest.mark.django_db
def test_U069_BB_05(speaker, msgs, mocker):
    question = QuestionFactory(event=speaker.event, target="speaker")
    AnswerFactory(question=question, speaker=speaker, submission=None, answer="same")
    log = mocker.spy(SpeakerProfile, "log_action")
    save = mocker.spy(user_views.QuestionsForm, "save")
    view, request = _profile_view(
        speaker, {"form": "questions", f"question_{question.pk}": "same"}
    )
    resp = view.post(request)
    save.assert_called_once()
    log.assert_not_called()
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(speaker.event)

@pytest.mark.django_db
def test_U069_BB_06(speaker, msgs):
    view, request = _profile_view(speaker, {"form": "profile", "name": ""})
    view.args = ()
    resp = view.post(request)
    assert resp.status_code == 200
    assert resp.context_data["profile_form"].errors
    speaker.refresh_from_db()
    assert speaker.name == "Old"
    msgs.success.assert_not_called()
