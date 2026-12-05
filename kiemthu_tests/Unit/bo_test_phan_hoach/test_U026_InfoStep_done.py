# U026 (InfoStep.done) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.contrib.messages import get_messages
from django.contrib.messages.storage.fallback import FallbackStorage
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep, ProfileStep
from pretalx.person.enums import EmailVerificationState
from pretalx.submission.models import Resource, Submission, SubmissionStates
from tests.factories import (
    EventFactory,
    ResourceFactory,
    SubmitterAccessCodeFactory,
    SubmissionFactory,
    SpeakerFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TrackFactory,
    UserFactory,
)
from tests.utils import make_request


def _init_session(request, data=None):
    request.session["cfp"] = {"tmp1": {"data": data or {}, "initial": {}, "files": {}}}
    request.resolver_match = SimpleNamespace(kwargs={"event": request.event.slug, "tmpid": "tmp1"})
    request._messages = FallbackStorage(request)
    return request

RES_MGMT = {
    "resource-TOTAL_FORMS": "1",
    "resource-INITIAL_FORMS": "0",
    "resource-MIN_NUM_FORMS": "0",
    "resource-MAX_NUM_FORMS": "1000",
}

def _info_setup(state, resources=True, info=None, res_data=None, code=None):
    event = EventFactory()
    if resources:
        event.cfp.fields["resources"]["visibility"] = "optional"
        event.cfp.save()
    st = SubmissionTypeFactory(event=event)
    user = UserFactory(email_verification_state=state)
    request = make_request(event, user=user, path=f"/{event.slug}/submit/tmp1/info/")
    data = {"info": {"title": "My Talk", "abstract": "Abs", "content_locale": "en",
                     "submission_type": st.pk, **(info or {})}}
    if res_data is not None:
        data["info__resources"] = {**RES_MGMT, **res_data}
    _init_session(request, data)
    if code:
        request.session["cfp"]["tmp1"]["code"] = code
    return event, st, user, request

def _msgs(request):
    return [str(m) for m in get_messages(request)]


@pytest.mark.django_db
def test_U026_BB_01(mocker):
    event, st, user, request = _info_setup(
        EmailVerificationState.VERIFIED,
        res_data={"resource-0-description": "Slides", "resource-0-link": "https://a.org"},
    )
    spy = mocker.spy(steps_module, "create_submission")
    InfoStep(event).done(request)
    kw = spy.call_args.kwargs
    assert kw["send_initial_mails"] is True and kw["speakers"] == [user]
    assert request.submission.state == SubmissionStates.SUBMITTED
    assert Resource.objects.filter(submission=request.submission, link="https://a.org").exists()
    assert any(m.startswith("Congratulations, you’ve submitted your proposal! You can continue to make changes") for m in _msgs(request))


@pytest.mark.django_db
def test_U026_BB_02(mocker):
    event, st, user, request = _info_setup(EmailVerificationState.UNVERIFIED, resources=False)
    code = SubmitterAccessCodeFactory(event=event, code="XYZ")
    request.access_code = code
    spy = mocker.spy(steps_module, "create_submission")
    InfoStep(event).done(request, draft=True)
    assert spy.call_args.kwargs["submission"].access_code == code
    assert spy.call_args.kwargs["send_initial_mails"] is False
    assert request.submission.state == SubmissionStates.DRAFT
    assert "Your draft has been saved. Confirm your email address to continue." in _msgs(request)


@pytest.mark.django_db
def test_U026_BB_03(mocker):
    event, st, user, request = _info_setup(
        EmailVerificationState.UNVERIFIED,
        info={"additional_speaker": ["a@x.org"]},
        res_data={"resource-INITIAL_FORMS": "1", "resource-0-DELETE": "on"},
    )
    sub = SubmissionFactory(event=event, state=SubmissionStates.DRAFT, submission_type=st)
    sub.speakers.add(SpeakerFactory(user=user, event=event))
    res = ResourceFactory(submission=sub, link="https://old")
    request.session["cfp"]["tmp1"]["data"]["info__resources"]["resource-0-id"] = str(res.pk)
    request.session["cfp"]["tmp1"]["code"] = sub.code
    spy_submit = mocker.patch("pretalx.cfp.flow.steps.submit_draft")
    InfoStep(event).done(request)
    spy_submit.assert_called_once_with(sub, user=user, invite_addresses=["a@x.org"])
    assert not Resource.objects.filter(pk=res.pk).exists()
    assert "Congratulations, you’ve submitted your proposal! Confirm your email address to continue." in _msgs(request)


@pytest.mark.django_db
def test_U026_BB_04(mocker):
    event, st, user, request = _info_setup(
        EmailVerificationState.VERIFIED,
        info={"additional_speaker": ["a@x.org"]},
        res_data={"resource-0-link": "not-a-valid-url"},
    )
    sub = SubmissionFactory(event=event, state=SubmissionStates.SUBMITTED, submission_type=st)
    sub.speakers.add(SpeakerFactory(user=user, event=event))
    step = InfoStep(event)
    step.dedraft_submission = sub  # submission đã tồn tại (không phải draft)
    spy_apply = mocker.patch("pretalx.cfp.flow.steps.apply_invite_addresses")
    spy_submit = mocker.patch("pretalx.cfp.flow.steps.submit_draft")
    step.done(request, draft=True)
    spy_apply.assert_called_once_with(sub, ["a@x.org"], sender=user)
    spy_submit.assert_not_called()
    assert Resource.objects.filter(submission=sub).count() == 0
    assert "Your draft was saved. You can continue to edit it as long as the CfP is open." in _msgs(request)


@pytest.mark.parametrize(
    "res_data",
    [{"resource-0-DELETE": "on"}, {}],
    ids=["U026-BB-05", "U026-BB-06"],
)
@pytest.mark.django_db
def test_info_done_resource_noop(res_data):
    event, st, user, request = _info_setup(EmailVerificationState.VERIFIED, res_data=res_data)
    InfoStep(event).done(request)
    assert Submission.objects.filter(pk=request.submission.pk).exists()
    assert Resource.objects.filter(submission=request.submission).count() == 0
