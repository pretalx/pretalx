# U297 (SubmissionSpeakersReorder.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.test import RequestFactory
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import (
    Anonymise,
    SubmissionContent,
    SubmissionDelete,
    SubmissionSpeakersReorder,
)


pytestmark = pytest.mark.unit

@pytest.fixture
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

def _make_submission_content_view(
    monkeypatch,
    *,
    created=True,
    speaker_form=None,
    questions_valid=True,
    questions_changed=False,
    formset=None,
    permission_action="create",
):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/new/")
    request.event = SimpleNamespace(pk=1)
    request.user = SimpleNamespace(pk=2)

    view = SubmissionContent()
    view.request = request
    view.args = ()
    view.kwargs = {}
    view.new_speaker_form = speaker_form
    view._questions_form = SimpleNamespace(
        is_valid=lambda: questions_valid,
        serialize_answers=lambda: {"q": "a"},
        save=lambda submission: None,
        has_changed=lambda: questions_changed,
    )
    view._formset = formset
    view.permission_action = permission_action
    view.get_success_url = lambda: "/orga/submissions/SUB1/"
    view.form_invalid = lambda form: ("invalid", form)
    view.get = lambda req, *args, **kwargs: ("get-fallback",)

    error_msgs = []
    success_msgs = []
    monkeypatch.setattr(
        submission_views.messages,
        "error",
        lambda req, msg: error_msgs.append(str(msg)),
    )
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )

    logged = []
    instance = SimpleNamespace(
        pk=None if created else 42,
        _state=SimpleNamespace(adding=created),
        event=None,
        get_instance_data=lambda: {"title": "Talk"},
        log_action=lambda *args, **kwargs: logged.append((args, kwargs)),
    )
    form = SimpleNamespace(
        instance=instance,
        cleaned_data={"tags": ["t1"]},
        scheduling_kwargs=lambda: None,
        has_changed=lambda: False,
    )
    return view, form, error_msgs, success_msgs, logged


def test_submission_speakers_reorder_post_empty_order(noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/ABC/speakers/reorder/", {})
    request.user = SimpleNamespace(pk=1)
    view = SubmissionSpeakersReorder()
    view.object = SimpleNamespace(pk=10)

    response = view.post(request)

    assert response.status_code == 400


def test_submission_speakers_reorder_post_success(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/ABC/speakers/reorder/", {"order": "2,1"})
    request.user = SimpleNamespace(pk=1)
    view = SubmissionSpeakersReorder()
    view.object = SimpleNamespace(pk=10)
    calls = []
    monkeypatch.setattr(
        submission_views,
        "reorder_speakers",
        lambda obj, **kwargs: calls.append((obj, kwargs)),
    )

    response = view.post(request)

    assert response.status_code == 204
    assert calls == [
        (
            view.object,
            {"role_ids": ["2", "1"], "person": request.user, "orga": True},
        )
    ]
