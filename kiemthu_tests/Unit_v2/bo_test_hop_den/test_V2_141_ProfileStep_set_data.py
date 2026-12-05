"""V2-141 (ProfileStep.set_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self có request, request.method, POST avatar_action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
@pytest.mark.parametrize(
    "method, post_data, expected_action",
    [
        ("post", {"avatar_action": "remove"}, "remove"),
        ("post", {"avatar_action": "keep"}, None),
        ("post", {}, None),
        ("get", None, None),
    ],
    ids=["U202-BB-01", "U202-BB-02", "U202-BB-03", "U202-BB-04"],
)
def test_profile_step_set_data(method, post_data, expected_action):
    event = EventFactory()
    request = make_request(event, method=method, path=f"/{event.slug}/submit/tmp1/profile/")
    if post_data is not None:
        request.POST = post_data
    _init_session(request, {"profile": {}})
    step = ProfileStep(event)
    step.request = request
    step.set_data({"name": "A"})
    stored = request.session["cfp"]["tmp1"]["data"]["profile"]
    assert stored["name"] == "A"
    if expected_action:
        assert stored["avatar_action"] == expected_action
    else:
        assert "avatar_action" not in stored

@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; "
    "self.request.method ném AttributeError khi step chưa gán request",
    raises=AttributeError,
    strict=True,
)
def test_U202_BB_05():
    event = EventFactory()
    step = ProfileStep(event)  # chưa gán request (request=None)
    step.cfp_session = {"data": {"profile": {}}, "initial": {}, "files": {}}
    step.set_data({"name": "A"})
    assert step.cfp_session["data"]["profile"] == {"name": "A"}
