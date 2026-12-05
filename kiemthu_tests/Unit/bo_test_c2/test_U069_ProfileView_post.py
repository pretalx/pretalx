# U069 (ProfileView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.http import HttpResponse
from django.test import RequestFactory
from django.views.generic import TemplateView
from pretalx.cfp.views import user as user_views
from pretalx.submission.models import SubmissionStates


pytestmark = pytest.mark.unit

def _disable_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(
        transaction.Atomic, "__exit__", lambda self, exc_type, exc_val, exc_tb: False
    )

def _patch_messages(monkeypatch):
    recorded = []
    monkeypatch.setattr(
        user_views.messages,
        "success",
        lambda req, msg: recorded.append(("success", str(msg))),
    )
    monkeypatch.setattr(
        user_views.messages,
        "info",
        lambda req, msg: recorded.append(("info", str(msg))),
    )
    monkeypatch.setattr(
        user_views.messages,
        "error",
        lambda req, msg: recorded.append(("error", str(msg))),
    )
    return recorded

def _make_profile_post_view(monkeypatch, data=None):
    _disable_atomic(monkeypatch)
    msgs = _patch_messages(monkeypatch)
    redirects = []
    monkeypatch.setattr(
        user_views,
        "redirect",
        lambda to, **kw: redirects.append((to, kw)) or HttpResponse(status=302),
    )

    logged = []
    speaker = SimpleNamespace(
        pk=10,
        get_instance_data=lambda: {"name": "New"},
        log_action=lambda action, **kw: logged.append((action, kw)),
    )
    monkeypatch.setattr(
        user_views.SpeakerProfile,
        "objects",
        SimpleNamespace(
            with_user_data=lambda: SimpleNamespace(
                get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"name": "Old"})
            )
        ),
    )

    request = RequestFactory().post("/profile/", data=data or {})
    request.event = SimpleNamespace(slug="ev")
    request.user = SimpleNamespace(get_speaker=lambda ev: speaker)

    view = user_views.ProfileView()
    view.request = request
    view.__dict__["login_form"] = SimpleNamespace(is_bound=False, is_valid=lambda: False)
    view.__dict__["profile_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False
    )
    view.__dict__["questions_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False
    )
    return view, request, speaker, msgs, redirects, logged

def _make_edit_form_valid_setup(
    monkeypatch,
    *,
    state=SubmissionStates.SUBMITTED,
    adding=False,
    form_changed=False,
    qform_changed=False,
    formset=None,
    post_data=None,
    limit_message=None,
    access_code=None,
):
    _disable_atomic(monkeypatch)
    msgs = _patch_messages(monkeypatch)
    redirects = []
    monkeypatch.setattr(
        user_views,
        "redirect",
        lambda to, **kw: redirects.append(to) or HttpResponse(status=302),
    )
    applied = []
    monkeypatch.setattr(
        user_views,
        "apply_field_changes",
        lambda obj, changed: applied.append((obj, changed)),
    )
    monkeypatch.setattr(
        user_views,
        "reverse",
        lambda name, kwargs=None: f"/restart/{kwargs['event']}/{kwargs['code']}/",
    )
    monkeypatch.setattr(
        user_views.Submission,
        "all_objects",
        SimpleNamespace(
            get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"title": "Old"})
        ),
    )

    logged = []
    instance = SimpleNamespace(
        pk=1,
        code="SUB1",
        state=state,
        access_code=access_code,
        _state=SimpleNamespace(adding=adding),
        get_instance_data=lambda: {"title": "New"},
        log_action=lambda action, **kw: logged.append((action, kw)),
    )
    form = SimpleNamespace(
        instance=instance,
        changed_data=["title"] if form_changed else [],
        has_changed=lambda: form_changed,
        save=lambda: None,
    )
    qform = SimpleNamespace(
        serialize_answers=lambda: {"q": "a"},
        has_changed=lambda: qform_changed,
        save=lambda: None,
    )

    request = RequestFactory().post("/edit/", data=post_data or {})
    request.event = SimpleNamespace(slug="ev")
    request.user = SimpleNamespace(pk=9)

    view = user_views.SubmissionsEditView()
    view.request = request
    view.args = ()
    view.kwargs = {}
    view.__dict__["object"] = SimpleNamespace(
        urls=SimpleNamespace(user_base="/user/sub/")
    )
    view.__dict__["formset"] = formset
    view.__dict__["qform"] = qform
    view.__dict__["submission_limit_message"] = limit_message
    monkeypatch.setattr(view, "save_formset", lambda obj: None)
    monkeypatch.setattr(
        view, "get", lambda req, *a, **kw: HttpResponse("invalid-formset")
    )
    return view, form, msgs, redirects, logged, applied


def test_profile_view_post_cancel_email_change(monkeypatch):
    view, request, _, msgs, redirects, _ = _make_profile_post_view(
        monkeypatch, data={"form": "cancel_email_change"}
    )
    cancelled = []
    monkeypatch.setattr(
        user_views, "cancel_email_change", lambda u: cancelled.append(u)
    )

    resp = view.post(request)

    assert resp.status_code == 302
    assert cancelled == [request.user]
    assert redirects == [("cfp:event.user.view", {"event": "ev"})]
    assert len(msgs) == 1 and msgs[0][0] == "success"


@pytest.mark.parametrize(
    ("email_change_requested", "changed_data"),
    ((True, ["contact_email"]), (False, [])),
)
def test_profile_view_post_login_form(
    monkeypatch, email_change_requested, changed_data
):
    view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch)
    saved = []
    view.__dict__["login_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=lambda: saved.append(True),
        email_change_requested=email_change_requested,
        changed_data=changed_data,
        cleaned_data={"email": "new@example.com"},
    )

    resp = view.post(request)

    assert resp.status_code == 302
    assert saved == [True]
    assert redirects == [("cfp:event.user.view", {"event": "ev"})]
    assert any(kind == "info" for kind, _ in msgs) is email_change_requested
    assert bool(logged) is ("contact_email" in changed_data)


@pytest.mark.parametrize("has_changed", (True, False))
def test_profile_view_post_profile_form(monkeypatch, has_changed):
    view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch)
    saved = []
    view.__dict__["profile_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=lambda: saved.append(True),
        has_changed=lambda: has_changed,
        instance=SimpleNamespace(get_instance_data=lambda: {"name": "Updated"}),
    )

    resp = view.post(request)

    assert resp.status_code == 302
    assert saved == [True]
    assert bool(logged) is has_changed
    assert msgs[-1][0] == "success"
    assert redirects == [("cfp:event.user.view", {"event": "ev"})]


@pytest.mark.parametrize("has_changed", (True, False))
def test_profile_view_post_questions_form(monkeypatch, has_changed):
    view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch)
    saved = []
    view.__dict__["questions_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=lambda: saved.append(True),
        has_changed=lambda: has_changed,
        serialize_answers=lambda: {"q1": "a1"},
    )

    resp = view.post(request)

    assert resp.status_code == 302
    assert saved == [True]
    assert bool(logged) is has_changed
    assert msgs[-1][0] == "success"
    assert redirects == [("cfp:event.user.view", {"event": "ev"})]


def test_profile_view_post_falls_back_to_super_get(monkeypatch):
    view, request, _, _, _, _ = _make_profile_post_view(monkeypatch)
    monkeypatch.setattr(
        TemplateView, "get", lambda self, req, *a, **kw: HttpResponse("get-ok")
    )

    resp = view.post(request)

    assert resp.status_code == 200
    assert resp.content == b"get-ok"
