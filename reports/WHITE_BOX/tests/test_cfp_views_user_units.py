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


@pytest.mark.parametrize(
    ("bound", "can_edit"),
    ((True, True), (False, False)),
)
def test_profile_view_profile_form_passes_expected_kwargs(monkeypatch, bound, can_edit):
    captured = {}

    def fake_form(**kwargs):
        captured.update(kwargs)
        return "profile-form"

    monkeypatch.setattr(user_views, "is_form_bound", lambda req, name: bound)
    monkeypatch.setattr(user_views, "SpeakerProfileForm", fake_form)

    speaker = SimpleNamespace(pk=7)
    event = SimpleNamespace(
        cfp_flow=SimpleNamespace(get_step_config=lambda step: {"fields": ["name"]})
    )
    request = RequestFactory().post("/profile/", data={"name": "Ada"})
    request.event = event
    request.user = SimpleNamespace(get_speaker=lambda ev: speaker)

    view = user_views.ProfileView()
    view.request = request
    view.__dict__["can_edit_speaker"] = can_edit

    result = view.profile_form

    assert result == "profile-form"
    assert captured["instance"] is speaker
    assert captured["event"] is event
    assert captured["read_only"] is (not can_edit)
    assert captured["with_email"] is False
    assert captured["field_configuration"] == ["name"]
    if bound:
        assert captured["data"] is request.POST
        assert captured["files"] is request.FILES
    else:
        assert captured["data"] is None
        assert captured["files"] is None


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


def test_submission_confirm_view_dispatch_anonymous_redirects(monkeypatch):
    monkeypatch.setattr(
        user_views, "get_login_redirect", lambda req: HttpResponse("login", status=302)
    )
    request = RequestFactory().get("/confirm/")
    request.user = SimpleNamespace(is_anonymous=True)

    resp = user_views.SubmissionConfirmView().dispatch(request)

    assert resp.status_code == 302
    assert resp.content == b"login"


def test_submission_confirm_view_dispatch_without_perm_renders_error(monkeypatch):
    rendered = []
    monkeypatch.setattr(
        user_views,
        "render",
        lambda req, tpl, ctx: rendered.append((tpl, ctx)) or HttpResponse("err"),
    )
    request = RequestFactory().get("/confirm/")
    request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: False)
    view = user_views.SubmissionConfirmView()
    view.__dict__["submission"] = SimpleNamespace(code="ABC")

    resp = view.dispatch(request)

    assert resp.content == b"err"
    assert rendered == [("cfp/event/user_submission_confirm_error.html", {})]


def test_submission_confirm_view_dispatch_with_perm_calls_super(monkeypatch):
    monkeypatch.setattr(
        user_views.LoggedInEventPageMixin,
        "dispatch",
        lambda self, req, *a, **kw: HttpResponse("super-ok"),
    )
    request = RequestFactory().get("/confirm/")
    request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: True)
    view = user_views.SubmissionConfirmView()
    view.__dict__["submission"] = SimpleNamespace(code="ABC")

    resp = view.dispatch(request)

    assert resp.content == b"super-ok"


@pytest.mark.parametrize(
    ("flag", "requires_signup", "state", "expected"),
    (
        (True, True, SubmissionStates.ACCEPTED, True),
        (False, True, SubmissionStates.ACCEPTED, False),
        (True, False, SubmissionStates.ACCEPTED, False),
        (True, True, SubmissionStates.SUBMITTED, False),
    ),
)
def test_submissions_edit_view_signup_enabled(flag, requires_signup, state, expected):
    view = user_views.SubmissionsEditView()
    view.request = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda k: flag))
    view.__dict__["object"] = SimpleNamespace(
        requires_signup=requires_signup, state=state
    )

    assert bool(view.signup_enabled) is expected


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


def test_submissions_edit_view_form_valid_returns_get_on_invalid_formset(monkeypatch):
    bad_formset = SimpleNamespace(is_valid=lambda: False)
    view, form, _, _, _, _ = _make_edit_form_valid_setup(
        monkeypatch, formset=bad_formset
    )

    resp = view.form_valid(form)

    assert resp.content == b"invalid-formset"


def test_submissions_edit_view_form_valid_logs_changes_for_non_draft(monkeypatch):
    good_formset = SimpleNamespace(is_valid=lambda: True, has_changed=lambda: False)
    view, form, msgs, redirects, logged, applied = _make_edit_form_valid_setup(
        monkeypatch,
        state=SubmissionStates.SUBMITTED,
        form_changed=True,
        formset=good_formset,
    )

    resp = view.form_valid(form)

    assert resp.status_code == 302
    assert len(applied) == 1
    assert len(logged) == 1
    assert msgs == [("success", str(user_views.phrases.base.saved))]
    assert redirects == ["/user/sub/"]


def test_submissions_edit_view_form_valid_skips_log_when_unchanged(monkeypatch):
    view, form, msgs, redirects, logged, applied = _make_edit_form_valid_setup(
        monkeypatch,
        state=SubmissionStates.SUBMITTED,
        form_changed=False,
        qform_changed=False,
        formset=None,
    )

    resp = view.form_valid(form)

    assert resp.status_code == 302
    assert applied == []
    assert logged == []
    assert msgs == [("success", str(user_views.phrases.base.saved))]
    assert redirects == ["/user/sub/"]


def test_submissions_edit_view_form_valid_dedraft_blocked_by_limit(monkeypatch):
    view, form, msgs, redirects, _, _ = _make_edit_form_valid_setup(
        monkeypatch,
        state=SubmissionStates.DRAFT,
        post_data={"action": "dedraft"},
        limit_message="Limit reached",
    )

    resp = view.form_valid(form)

    assert resp.status_code == 302
    assert ("error", "Limit reached") in msgs
    assert redirects == ["/user/sub/"]


@pytest.mark.parametrize(
    ("access_code", "expected_url"),
    (
        (SimpleNamespace(code="VIP"), "/restart/ev/SUB1/?access_code=VIP"),
        (None, "/restart/ev/SUB1/"),
    ),
)
def test_submissions_edit_view_form_valid_dedraft_redirects_to_restart(
    monkeypatch, access_code, expected_url
):
    view, form, _, redirects, _, _ = _make_edit_form_valid_setup(
        monkeypatch,
        state=SubmissionStates.DRAFT,
        post_data={"action": "dedraft"},
        limit_message=None,
        access_code=access_code,
    )

    resp = view.form_valid(form)

    assert resp.status_code == 302
    assert redirects == [expected_url]


def test_delete_account_view_post_confirmed(monkeypatch):
    msgs = _patch_messages(monkeypatch)
    deactivated = []
    logged_out = []
    monkeypatch.setattr(
        user_views, "deactivate_user", lambda u: deactivated.append(u)
    )
    monkeypatch.setattr(user_views, "logout", lambda req: logged_out.append(req))
    monkeypatch.setattr(
        user_views, "redirect", lambda to: HttpResponse(to, status=302)
    )

    request = RequestFactory().post("/delete/", data={"really": "1"})
    request.user = SimpleNamespace(pk=5)
    request.event = SimpleNamespace(
        urls=SimpleNamespace(base="/ev/", user="/ev/me/")
    )

    resp = user_views.DeleteAccountView.post(request, "ev")

    assert resp.status_code == 302
    assert resp.content == b"/ev/"
    assert deactivated == [request.user]
    assert logged_out == [request]
    assert msgs[0][0] == "success"


def test_delete_account_view_post_unconfirmed(monkeypatch):
    msgs = _patch_messages(monkeypatch)
    monkeypatch.setattr(
        user_views, "redirect", lambda to: HttpResponse(to, status=302)
    )

    request = RequestFactory().post("/delete/", data={})
    request.user = SimpleNamespace(pk=5)
    request.event = SimpleNamespace(
        urls=SimpleNamespace(base="/ev/", user="/ev/me/")
    )

    resp = user_views.DeleteAccountView.post(request, "ev")

    assert resp.status_code == 302
    assert resp.content == b"/ev/me/?really"
    assert msgs[0][0] == "error"
