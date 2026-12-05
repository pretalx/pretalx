# U029 (SubmissionsEditView.form_valid) — Bộ test Hộp trắng (C2)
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
