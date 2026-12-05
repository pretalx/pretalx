# U008 (SubmissionContent.form_valid) — Bộ test Hộp trắng (C2)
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


def test_submission_content_form_valid_invalid_speaker_form(monkeypatch, noop_atomic):
    speaker_form = SimpleNamespace(is_valid=lambda: False)
    view, form, *_ = _make_submission_content_view(
        monkeypatch, created=True, speaker_form=speaker_form
    )

    result = view.form_valid(form)

    assert result == ("invalid", form)


def test_submission_content_form_valid_invalid_questions_form(
    monkeypatch, noop_atomic
):
    view, form, error_msgs, *_ = _make_submission_content_view(
        monkeypatch, created=True, questions_valid=False
    )

    result = view.form_valid(form)

    assert result == ("get-fallback",)
    assert len(error_msgs) == 1


def test_submission_content_form_valid_invalid_formset_on_update(
    monkeypatch, noop_atomic
):
    formset = SimpleNamespace(is_valid=lambda: False)
    view, form, error_msgs, *_ = _make_submission_content_view(
        monkeypatch, created=False, formset=formset
    )

    result = view.form_valid(form)

    assert result == ("get-fallback",)
    assert len(error_msgs) == 1


def test_submission_content_form_valid_create_with_scheduling_and_speaker_mail_error(
    monkeypatch, noop_atomic
):
    def fail_add_speaker(inst, *, user):
        raise submission_views.SendMailException("mail boom")

    speaker_form = SimpleNamespace(
        is_valid=lambda: True,
        has_speaker_data=True,
        add_speaker_to=fail_add_speaker,
    )
    view, form, error_msgs, success_msgs, _ = _make_submission_content_view(
        monkeypatch,
        created=True,
        speaker_form=speaker_form,
        permission_action="edit",
    )
    form.scheduling_kwargs = lambda: {"room": 1}
    wip_calls = []
    monkeypatch.setattr(submission_views, "create_submission", lambda **kwargs: None)
    monkeypatch.setattr(
        submission_views,
        "set_wip_slot",
        lambda obj, **kw: wip_calls.append((obj, kw)),
    )

    response = view.form_valid(form)

    assert response.status_code == 302
    assert response.url == "/orga/submissions/SUB1/"
    assert wip_calls == [(form.instance, {"room": 1})]
    assert error_msgs == ["mail boom"]
    assert len(success_msgs) == 1


def test_submission_content_form_valid_create_without_speaker_data(
    monkeypatch, noop_atomic
):
    view, form, error_msgs, success_msgs, _ = _make_submission_content_view(
        monkeypatch,
        created=True,
        speaker_form=None,
        permission_action="create",
    )
    monkeypatch.setattr(submission_views, "create_submission", lambda **kwargs: None)

    response = view.form_valid(form)

    assert response.status_code == 302
    assert error_msgs == []
    assert success_msgs == []


def test_submission_content_form_valid_update_with_formset_and_change_logging(
    monkeypatch, noop_atomic
):
    formset = SimpleNamespace(is_valid=lambda: True, has_changed=lambda: True)
    view, form, _, success_msgs, logged = _make_submission_content_view(
        monkeypatch,
        created=False,
        formset=formset,
        permission_action="edit",
    )
    old_submission = SimpleNamespace(get_instance_data=lambda: {"title": "Old"})
    monkeypatch.setattr(
        submission_views.Submission,
        "objects",
        SimpleNamespace(get=lambda pk: old_submission),
    )
    monkeypatch.setattr(
        submission_views.CreateOrUpdateView,
        "form_valid",
        lambda self, f, skip_logging=False: "super-result",
    )
    saved_formsets = []
    monkeypatch.setattr(
        submission_views,
        "save_related_formset",
        lambda fs, parent, fk_field: saved_formsets.append((fs, parent, fk_field)),
    )
    monkeypatch.setattr(submission_views, "json_roundtrip", lambda data: data)

    result = view.form_valid(form)

    assert result == "super-result"
    assert saved_formsets == [(formset, form.instance, "submission")]
    assert len(success_msgs) == 1
    assert len(logged) == 1
    assert logged[0][0] == (".update",)


def test_submission_content_form_valid_update_without_formset_or_changes(
    monkeypatch, noop_atomic
):
    view, form, _, success_msgs, logged = _make_submission_content_view(
        monkeypatch,
        created=False,
        formset=None,
        permission_action="edit",
    )
    old_submission = SimpleNamespace(get_instance_data=lambda: None)
    monkeypatch.setattr(
        submission_views.Submission,
        "objects",
        SimpleNamespace(get=lambda pk: old_submission),
    )
    monkeypatch.setattr(
        submission_views.CreateOrUpdateView,
        "form_valid",
        lambda self, f, skip_logging=False: "super-result",
    )

    result = view.form_valid(form)

    assert result == "super-result"
    assert len(success_msgs) == 1
    assert logged == []
