# U250 (Anonymise.form_valid) — Bộ test Hộp trắng (C2)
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
