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
    ("draft", "verified", "access_code", "expected_state", "expected_snippet"),
    (
        (True, False, "CODE1", SubmissionStates.DRAFT, "Confirm your email"),
        (False, False, None, SubmissionStates.SUBMITTED, "Confirm your email"),
        (True, True, None, SubmissionStates.DRAFT, "draft was saved"),
        (False, True, None, SubmissionStates.SUBMITTED, "submitted your proposal"),
    ),
)
def test_info_step_done_creating_new_submission_branches(
    monkeypatch, draft, verified, access_code, expected_state, expected_snippet
):
    step, event = _make_info_step(resources_enabled=False)
    request = _make_request(verified=verified, access_code=access_code)

    instance = SimpleNamespace(
        _state=SimpleNamespace(adding=True),
        event=None,
        state=None,
        access_code=None,
    )
    created_submission = SimpleNamespace(pk=1)
    form = SimpleNamespace(
        is_valid=lambda: True,
        instance=instance,
        cleaned_data={"tags": ["t1"], "additional_speaker": ["a@example.com"]},
        save=lambda commit=True: None,
    )
    monkeypatch.setattr(step, "get_form", lambda from_storage=False: form)

    create_calls = []
    monkeypatch.setattr(
        steps_module,
        "create_submission",
        lambda **kwargs: create_calls.append(kwargs) or created_submission,
    )
    sent_messages = []
    monkeypatch.setattr(
        steps_module.messages,
        "success",
        lambda req, msg: sent_messages.append(str(msg)),
    )

    step.done(request, draft=draft)

    assert instance.event is event
    assert instance.state == expected_state
    assert instance.access_code == access_code
    assert create_calls[0]["send_initial_mails"] is (not draft)
    assert create_calls[0]["tags"] == ["t1"]
    assert request.submission is created_submission
    assert expected_snippet in sent_messages[0]


@pytest.mark.parametrize(
    ("draft", "initial_state", "expect_submit_draft"),
    (
        (False, SubmissionStates.DRAFT, True),
        (True, SubmissionStates.DRAFT, False),
        (False, SubmissionStates.SUBMITTED, False),
    ),
)
def test_info_step_done_updating_existing_submission_branches(
    monkeypatch, draft, initial_state, expect_submit_draft
):
    step, _ = _make_info_step(resources_enabled=False)
    request = _make_request(verified=True)

    submission = SimpleNamespace(state=initial_state)
    form = SimpleNamespace(
        is_valid=lambda: True,
        instance=SimpleNamespace(_state=SimpleNamespace(adding=False)),
        cleaned_data={"additional_speaker": None},
        save=lambda: submission,
    )
    monkeypatch.setattr(step, "get_form", lambda from_storage=False: form)

    draft_calls = []
    invite_calls = []
    monkeypatch.setattr(
        steps_module,
        "submit_draft",
        lambda sub, **kwargs: draft_calls.append((sub, kwargs)),
    )
    monkeypatch.setattr(
        steps_module,
        "apply_invite_addresses",
        lambda sub, emails, **kwargs: invite_calls.append((sub, emails, kwargs)),
    )
    monkeypatch.setattr(steps_module.messages, "success", lambda req, msg: None)

    step.done(request, draft=draft)

    if expect_submit_draft:
        assert len(draft_calls) == 1
        assert invite_calls == []
    else:
        assert draft_calls == []
        assert len(invite_calls) == 1


def test_info_step_done_handles_resource_formset_branches(monkeypatch):
    step, _ = _make_info_step(resources_enabled=True)
    request = _make_request(verified=True)

    submission = SimpleNamespace(state=SubmissionStates.SUBMITTED)
    form = SimpleNamespace(
        is_valid=lambda: True,
        instance=SimpleNamespace(_state=SimpleNamespace(adding=False)),
        cleaned_data={},
        save=lambda: submission,
    )
    monkeypatch.setattr(step, "get_form", lambda from_storage=False: form)
    monkeypatch.setattr(steps_module, "apply_invite_addresses", lambda *a, **kw: None)
    monkeypatch.setattr(steps_module.messages, "success", lambda req, msg: None)

    deleted = []
    saved_resources = []

    delete_saved = SimpleNamespace(
        cleaned_data={"DELETE": True},
        instance=SimpleNamespace(pk=5, delete=lambda: deleted.append(5)),
        has_changed=lambda: False,
    )
    delete_unsaved = SimpleNamespace(
        cleaned_data={"DELETE": True},
        instance=SimpleNamespace(pk=None, delete=lambda: deleted.append("unsaved")),
        has_changed=lambda: False,
    )
    new_resource_obj = SimpleNamespace(
        submission=None, save=lambda: saved_resources.append(new_resource_obj)
    )
    changed_form = SimpleNamespace(
        cleaned_data={"DELETE": False},
        has_changed=lambda: True,
        save=lambda commit=True: new_resource_obj,
    )
    unchanged_form = SimpleNamespace(
        cleaned_data={},
        has_changed=lambda: False,
    )
    formset = SimpleNamespace(
        is_valid=lambda: True,
        forms=[delete_saved, delete_unsaved, changed_form, unchanged_form],
    )
    monkeypatch.setattr(
        step, "get_resource_formset", lambda submission, from_storage=False: formset
    )

    step.done(request, draft=False)

    assert deleted == [5]
    assert saved_resources == [new_resource_obj]
    assert new_resource_obj.submission is submission


def test_info_step_done_skips_invalid_resource_formset(monkeypatch):
    step, _ = _make_info_step(resources_enabled=True)
    request = _make_request(verified=True)

    submission = SimpleNamespace(state=SubmissionStates.SUBMITTED)
    form = SimpleNamespace(
        is_valid=lambda: True,
        instance=SimpleNamespace(_state=SimpleNamespace(adding=False)),
        cleaned_data={},
        save=lambda: submission,
    )
    monkeypatch.setattr(step, "get_form", lambda from_storage=False: form)
    monkeypatch.setattr(steps_module, "apply_invite_addresses", lambda *a, **kw: None)
    monkeypatch.setattr(steps_module.messages, "success", lambda req, msg: None)
    monkeypatch.setattr(
        step,
        "get_resource_formset",
        lambda submission, from_storage=False: SimpleNamespace(is_valid=lambda: False),
    )

    step.done(request, draft=False)

    assert request.submission is submission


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
