# U227 (InfoStep.get_form_initial) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('query, key, use_event_obj', [('', None, False), ('?submission_type={st}', 'submission_type', True), ('?track={tr}-security', 'track', True), ('?track=abc', None, False), ('?track=-5', None, False), ('?track={other_tr}', None, False)], ids=['U227-BB-01', 'U227-BB-02', 'U227-BB-03', 'U227-BB-04', 'U227-BB-05', 'U227-BB-06'])
def test_info_step_get_form_initial(query, key, use_event_obj):
    event = EventFactory()
    other_event = EventFactory()
    st = SubmissionTypeFactory(event=event)
    tr = TrackFactory(event=event)
    other_tr = TrackFactory(event=other_event)
    q = query.format(st=st.pk, st1=st.pk, tr=tr.pk, other_tr=other_tr.pk)
    request = make_request(event, path=f"/{event.slug}/submit/tmp1/info/{q}")
    _init_session(request)
    step = InfoStep(event)
    step.request = request
    result = step.get_form_initial()
    if key is None:
        assert "submission_type" not in result
        assert "track" not in result
    elif key == "submission_type":
        assert result["submission_type"] == st
    else:
        assert result["track"] == tr
