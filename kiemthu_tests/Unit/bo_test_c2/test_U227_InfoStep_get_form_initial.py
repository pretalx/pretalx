# U227 (InfoStep.get_form_initial) — Bộ test Hộp trắng (C2)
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


def test_info_step_get_form_initial_resolves_valid_and_ignores_invalid_params(
    monkeypatch,
):
    event = SimpleNamespace()
    step = InfoStep(event)
    request = RequestFactory().get(
        "/submit/?submission_type=12-talk&track=invalid-track"
    )
    request.event = event
    step.request = request
    step.cfp_session = {"initial": {"info": {"title": "Preset"}}}

    expected_type = SimpleNamespace(pk=12)
    monkeypatch.setattr(
        steps_module.SubmissionType,
        "objects",
        _DummyQuerySet(result=expected_type),
    )
    monkeypatch.setattr(
        steps_module.Track,
        "objects",
        _DummyQuerySet(result=None),
    )

    initial = step.get_form_initial()

    assert initial == {"title": "Preset", "submission_type": expected_type}


def test_info_step_get_form_initial_skips_missing_objects(monkeypatch):
    event = SimpleNamespace()
    step = InfoStep(event)
    request = RequestFactory().get("/submit/?track=99")
    request.event = event
    step.request = request
    step.cfp_session = {"initial": {}}

    track_qs = _DummyQuerySet(result=None)
    monkeypatch.setattr(steps_module.Track, "objects", track_qs)

    initial = step.get_form_initial()

    assert initial == {}
    assert track_qs.filter_kwargs == {"event": event, "pk": 99}
