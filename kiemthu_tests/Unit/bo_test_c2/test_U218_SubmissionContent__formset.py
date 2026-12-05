# U218 (SubmissionContent._formset) — Bộ test Hộp trắng (C2)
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
