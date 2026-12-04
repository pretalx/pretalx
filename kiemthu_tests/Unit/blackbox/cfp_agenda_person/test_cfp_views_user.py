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


@pytest.mark.django_db
def test_U069_BB_01(speaker, msgs, mocker):
    cancel = mocker.patch.object(user_views, "cancel_email_change")
    view, request = _profile_view(speaker, {"form": "cancel_email_change"})
    resp = view.post(request)
    cancel.assert_called_once_with(speaker.user)
    msgs.success.assert_called_once_with(request, phrases.base.email_change_cancelled)
    assert resp.url == _user_url(speaker.event)


def _login_data(**kw):
    return {"form": "login", "email": "a@x.org", "old_password": "", "password": "",
            "password_repeat": "", "contact_email": ""} | kw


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


def _confirm(submission, user):
    request = _request(submission.event, user, path="/confirm/")
    return SubmissionConfirmView.as_view()(
        request, event=submission.event.slug, code=submission.code
    )


@pytest.mark.django_db
def test_U264_BB_01(speaker):
    sub = SubmissionFactory(event=speaker.event, state="accepted")
    sub.speakers.add(speaker)
    resp = _confirm(sub, speaker.user)
    assert resp.status_code == 200
    assert resp.template_name == [SubmissionConfirmView.template_name]


@pytest.mark.django_db
def test_U264_BB_02(mocker):
    from django.contrib.auth.models import AnonymousUser

    sentinel = HttpResponse("login")
    login = mocker.patch.object(user_views, "get_login_redirect", return_value=sentinel)
    assert _confirm(SubmissionFactory(state="accepted"), AnonymousUser()) is sentinel
    login.assert_called_once()


@pytest.mark.django_db
def test_U264_BB_03(mocker):
    render = mocker.patch.object(user_views, "render", return_value=HttpResponse())
    sub = SubmissionFactory(state="accepted")
    resp = _confirm(sub, UserFactory())
    assert resp.status_code == 200
    assert render.call_args.args[1] == "cfp/event/user_submission_confirm_error.html"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "flag, requires, state, expected",
    [
        (True, True, "confirmed", True),
        (False, True, "confirmed", False),
        (True, False, "accepted", False),
        (True, True, "submitted", False),
    ],
    ids=["U265-BB-01", "U265-BB-02", "U265-BB-03", "U265-BB-04"],
)
def test_signup_enabled(flag, requires, state, expected):
    event = EventFactory(feature_flags={"attendee_signup": flag})
    sub = SubmissionFactory(event=event, state=state, attendee_signup_required=requires)
    view = make_view(SubmissionsEditView, _request(event, UserFactory()), code=sub.code)
    view.object = sub
    assert bool(view.signup_enabled) is expected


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


@pytest.mark.django_db
def test_U323_BB_01(msgs, mocker):
    user = UserFactory()
    event = EventFactory()
    deactivate = mocker.patch.object(user_views, "deactivate_user")
    logout = mocker.patch.object(user_views, "logout")
    request = _request(event, user, "post", {"really": "on"})
    resp = DeleteAccountView.post(request, event.slug)
    deactivate.assert_called_once_with(user)
    logout.assert_called_once_with(request)
    msgs.success.assert_called_once_with(request, "Your account has now been deleted.")
    assert resp.url == event.urls.base


@pytest.mark.django_db
def test_U323_BB_02(msgs):
    user, event = UserFactory(), EventFactory()
    request = _request(event, user, "post", {})
    resp = DeleteAccountView.post(request, event.slug)
    msgs.error.assert_called_once_with(request, "Are you really sure? Please tick the box")
    assert resp.url == event.urls.user + "?really"
    user.refresh_from_db()
    assert user.is_active is True
