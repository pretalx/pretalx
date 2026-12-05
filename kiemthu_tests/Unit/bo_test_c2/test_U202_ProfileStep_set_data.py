# U202 (ProfileStep.set_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep, ProfileStep
from pretalx.person.enums import EmailVerificationState
from pretalx.submission.models import SubmissionStates


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, result=None):
        self._result = result
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._result

def _make_info_step(resources_enabled=False):
    event = SimpleNamespace(cfp=SimpleNamespace(request_resources=resources_enabled))
    return InfoStep(event), event

def _make_request(*, verified=True, access_code=None):
    verification_state = (
        EmailVerificationState.VERIFIED
        if verified
        else EmailVerificationState.UNVERIFIED
    )
    request = SimpleNamespace(
        user=SimpleNamespace(email_verification_state=verification_state),
    )
    if access_code is not None:
        request.access_code = access_code
    return request


@pytest.mark.parametrize(
    ("request_obj", "expected_action"),
    (
        (None, None),
        (RequestFactory().get("/profile/"), None),
        (RequestFactory().post("/profile/", {}), None),
        (RequestFactory().post("/profile/", {"avatar_action": "keep"}), None),
        (RequestFactory().post("/profile/", {"avatar_action": "upload"}), "upload"),
    ),
)
def test_profile_step_set_data_persists_non_keep_avatar_action(
    request_obj, expected_action
):
    step = ProfileStep(SimpleNamespace())
    step.cfp_session = {"data": {}, "files": {}}
    if request_obj is None:
        del step.request
    else:
        step.request = request_obj

    step.set_data({"name": "Speaker"})

    profile_data = step.cfp_session["data"]["profile"]
    if expected_action is None:
        assert "avatar_action" not in profile_data
    else:
        assert profile_data["avatar_action"] == expected_action
