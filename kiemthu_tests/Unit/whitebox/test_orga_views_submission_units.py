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


def test_submission_delete_action_object_name():
    view = SubmissionDelete()
    view.object = SimpleNamespace(title="My Talk")

    view.use_confirm_dialog = True
    assert view.action_object_name == "My Talk"

    view.use_confirm_dialog = False
    assert view.action_object_name == ""


@pytest.mark.parametrize(
    ("current_slots", "is_scheduled"),
    (
        (None, False),
        (SimpleNamespace(exists=lambda: False), False),
        (SimpleNamespace(exists=lambda: True), True),
    ),
)
def test_submission_delete_action_text(current_slots, is_scheduled):
    view = SubmissionDelete()
    view.object = SimpleNamespace(current_slots=current_slots)

    result = str(view.action_text)

    if is_scheduled:
        assert "part of the current schedule" in result
    else:
        assert result == str(submission_views.phrases.base.delete_warning)


def test_submission_speakers_reorder_post_empty_order(noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/ABC/speakers/reorder/", {})
    request.user = SimpleNamespace(pk=1)
    view = SubmissionSpeakersReorder()
    view.object = SimpleNamespace(pk=10)

    response = view.post(request)

    assert response.status_code == 400


def test_submission_speakers_reorder_post_value_error(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/ABC/speakers/reorder/", {"order": "bad"})
    request.user = SimpleNamespace(pk=1)
    view = SubmissionSpeakersReorder()
    view.object = SimpleNamespace(pk=10)

    def fail_reorder(*args, **kwargs):
        raise ValueError("invalid")

    monkeypatch.setattr(submission_views, "reorder_speakers", fail_reorder)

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


def test_submission_content_formset_disabled():
    view = SubmissionContent()
    view._resources_enabled = False

    assert view._formset is None


@pytest.mark.parametrize(
    ("method", "has_submission"),
    (("POST", True), ("GET", False)),
)
def test_submission_content_formset_enabled(monkeypatch, method, has_submission):
    rf = RequestFactory()
    request = (
        rf.post("/orga/submissions/new/", {"a": "1"})
        if method == "POST"
        else rf.get("/orga/submissions/new/")
    )
    view = SubmissionContent()
    view._resources_enabled = True
    view.request = request
    view.submission = (
        SimpleNamespace(resources=SimpleNamespace(all=lambda: "existing-qs"))
        if has_submission
        else None
    )

    captured = {}

    class _DummyFormsetClass:
        def __init__(self, data, *, files, queryset, prefix):
            captured["data"] = data
            captured["files"] = files
            captured["queryset"] = queryset
            captured["prefix"] = prefix

    monkeypatch.setattr(
        submission_views, "inlineformset_factory", lambda *a, **kw: _DummyFormsetClass
    )
    monkeypatch.setattr(
        submission_views.Resource,
        "objects",
        SimpleNamespace(none=lambda: "none-qs"),
    )

    formset = view._formset

    assert isinstance(formset, _DummyFormsetClass)
    assert captured["prefix"] == "resource"
    if method == "POST":
        assert captured["data"] is request.POST
        assert captured["files"] is request.FILES
    else:
        assert captured["data"] is None
        assert captured["files"] is None
    assert captured["queryset"] == ("existing-qs" if has_submission else "none-qs")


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


def test_submission_content_form_valid_create_submission_error(
    monkeypatch, noop_atomic
):
    view, form, error_msgs, *_ = _make_submission_content_view(monkeypatch, created=True)

    def fail_create(**kwargs):
        raise submission_views.SubmissionError("cannot create")

    monkeypatch.setattr(submission_views, "create_submission", fail_create)

    result = view.form_valid(form)

    assert result == ("invalid", form)
    assert view.object is None
    assert error_msgs == ["cannot create"]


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


def test_submission_content_form_valid_create_with_speaker_added_no_message(
    monkeypatch, noop_atomic
):
    added = []
    speaker_form = SimpleNamespace(
        is_valid=lambda: True,
        has_speaker_data=True,
        add_speaker_to=lambda inst, *, user: added.append((inst, user)),
    )
    view, form, error_msgs, success_msgs, _ = _make_submission_content_view(
        monkeypatch,
        created=True,
        speaker_form=speaker_form,
        permission_action="create",
    )
    monkeypatch.setattr(submission_views, "create_submission", lambda **kwargs: None)

    response = view.form_valid(form)

    assert response.status_code == 302
    assert added == [(form.instance, view.request.user)]
    assert error_msgs == []
    assert success_msgs == []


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


def test_anonymise_form_valid_updates_and_redirects_to_next(monkeypatch):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/A1/anonymise/", {"action": "next"})
    view = Anonymise()
    view.request = request
    view.object = SimpleNamespace(
        is_anonymised=True,
        orga_urls=SimpleNamespace(anonymise="/orga/submissions/A1/anonymise/"),
    )
    view.next_unanonymised = SimpleNamespace(
        orga_urls=SimpleNamespace(anonymise="/orga/submissions/A2/anonymise/")
    )
    saved = []
    form = SimpleNamespace(save=lambda: saved.append(True))
    success_msgs = []
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )

    response = view.form_valid(form)

    assert saved == [True]
    assert "updated" in success_msgs[0].lower()
    assert response.status_code == 302
    assert response.url == "/orga/submissions/A2/anonymise/"


def test_anonymise_form_valid_marks_anonymised_and_redirects_to_self(monkeypatch):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/A1/anonymise/", {"action": "save"})
    view = Anonymise()
    view.request = request
    view.object = SimpleNamespace(
        is_anonymised=False,
        orga_urls=SimpleNamespace(anonymise="/orga/submissions/A1/anonymise/"),
    )
    view.next_unanonymised = None
    saved = []
    form = SimpleNamespace(save=lambda: saved.append(True))
    success_msgs = []
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )

    response = view.form_valid(form)

    assert saved == [True]
    assert "marked as anonymised" in success_msgs[0].lower()
    assert response.status_code == 302
    assert response.url == "/orga/submissions/A1/anonymise/"
