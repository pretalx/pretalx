# U040 (SubmitWizard.done) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.http import Http404, HttpResponse
from django.test import RequestFactory
from pretalx.cfp.views import wizard as wizard_views


pytestmark = pytest.mark.unit

def _disable_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(
        transaction.Atomic, "__exit__", lambda self, exc_type, exc_val, exc_tb: False
    )

def _patch_messages(monkeypatch):
    recorded = []
    monkeypatch.setattr(
        wizard_views.messages,
        "error",
        lambda req, msg: recorded.append(("error", str(msg))),
    )
    return recorded

def _make_step(
    identifier,
    *,
    applicable=True,
    completed=True,
    next_applicable=None,
    csp_update=None,
    response=None,
):
    done_calls = []
    step = SimpleNamespace(
        identifier=identifier,
        is_applicable=lambda req: applicable,
        is_completed=lambda req: completed,
        get_step_url=lambda req, query=None: f"/step/{identifier}/"
        + ("?draft=1" if query else ""),
        get_next_applicable=lambda req: next_applicable,
        get_csp_update=lambda req: csp_update,
        get=lambda req: response if response is not None else HttpResponse(f"get:{identifier}"),
        post=lambda req: response if response is not None else HttpResponse(f"post:{identifier}"),
        done=lambda req, **kw: done_calls.append(kw),
        done_calls=done_calls,
    )
    return step

def _make_wizard_request(
    method="GET",
    url="/submit/",
    data=None,
    *,
    is_open=True,
    access_code_obj=None,
    steps=None,
    authenticated=True,
):
    factory = RequestFactory()
    request = (
        factory.post(url, data=data or {})
        if method == "POST"
        else factory.get(url)
    )
    request.user = SimpleNamespace(is_authenticated=authenticated, pk=1)
    request.session = SimpleNamespace(session_key="sess-1")
    request.resolver_match = SimpleNamespace(kwargs={"tmpid": "tmp123"})
    request.submission = SimpleNamespace(code="NEWCODE")
    request.event = SimpleNamespace(
        slug="ev",
        cfp=SimpleNamespace(is_open_without_access_code=is_open),
        submitter_access_codes=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(first=lambda: access_code_obj)
        ),
        cfp_flow=SimpleNamespace(
            steps=steps or [],
            steps_dict={s.identifier: s for s in (steps or [])},
        ),
        urls=SimpleNamespace(user_submissions="/ev/me/submissions/"),
    )
    return request


def test_submit_wizard_done_redirects_on_existing_non_draft_submission(monkeypatch):
    monkeypatch.setattr(wizard_views, "cfp_session", lambda req: {"code": "EXIST"})
    monkeypatch.setattr(
        wizard_views.Submission,
        "all_objects",
        SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                exclude=lambda **ex: SimpleNamespace(exists=lambda: True)
            )
        ),
    )
    monkeypatch.setattr(
        wizard_views, "redirect", lambda to: HttpResponse(to, status=302)
    )
    request = _make_wizard_request(authenticated=True)

    resp = wizard_views.SubmitWizard().done(request)

    assert resp.status_code == 302
    assert resp.content == b"/ev/me/submissions/"


def test_submit_wizard_done_redirects_to_incomplete_step(monkeypatch):
    monkeypatch.setattr(wizard_views, "cfp_session", lambda req: {})
    monkeypatch.setattr(
        wizard_views, "redirect", lambda to: HttpResponse(to, status=302)
    )
    steps = [
        _make_step("skip", applicable=False),
        _make_step("info", applicable=True, completed=False),
    ]
    request = _make_wizard_request(steps=steps)

    resp = wizard_views.SubmitWizard().done(request, draft=True)

    assert resp.status_code == 302
    assert resp.content == b"/step/info/?draft=1"


def test_submit_wizard_done_redirects_when_lock_already_held(monkeypatch):
    monkeypatch.setattr(wizard_views, "cfp_session", lambda req: {})
    monkeypatch.setattr(wizard_views.cache, "add", lambda k, v, timeout=None: False)
    monkeypatch.setattr(
        wizard_views, "redirect", lambda to: HttpResponse(to, status=302)
    )
    steps = [_make_step("info", applicable=True, completed=True)]
    request = _make_wizard_request(steps=steps)

    resp = wizard_views.SubmitWizard().done(request, draft=False)

    assert resp.status_code == 302
    assert resp.content == b"/ev/me/submissions/"


def test_submit_wizard_done_converts_to_draft_when_limit_reached(monkeypatch):
    session_data = {}
    deleted_keys = []
    msgs = _patch_messages(monkeypatch)
    monkeypatch.setattr(wizard_views, "cfp_session", lambda req: session_data)
    monkeypatch.setattr(wizard_views.cache, "add", lambda k, v, timeout=None: True)
    monkeypatch.setattr(
        wizard_views.cache, "delete", lambda k: deleted_keys.append(k)
    )
    monkeypatch.setattr(
        wizard_views, "submission_limit_message", lambda ev, u: "Limit hit"
    )
    monkeypatch.setattr(
        wizard_views, "redirect", lambda to: HttpResponse(to, status=302)
    )
    step_user = _make_step("user", applicable=True, completed=True)
    step_info = _make_step("info", applicable=True, completed=True)
    request = _make_wizard_request(steps=[step_user, step_info])

    resp = wizard_views.SubmitWizard().done(request, draft=False)

    assert resp.status_code == 302
    assert deleted_keys == ["cfp_submit:sess-1:tmp123"]
    assert msgs == [("error", "Limit hit")]
    assert step_user.done_calls == [{}]
    assert step_info.done_calls == [{"draft": True}]
    assert session_data["code"] == "NEWCODE"


def test_submit_wizard_done_clears_lock_and_reraises_on_exception(monkeypatch):
    deleted_keys = []
    monkeypatch.setattr(wizard_views, "cfp_session", lambda req: {})
    monkeypatch.setattr(wizard_views.cache, "add", lambda k, v, timeout=None: True)
    monkeypatch.setattr(
        wizard_views.cache, "delete", lambda k: deleted_keys.append(k)
    )
    monkeypatch.setattr(wizard_views, "submission_limit_message", lambda ev, u: None)
    step_user = _make_step("user", applicable=True, completed=True)
    step_info = _make_step("info", applicable=True, completed=True)
    step_info.done = lambda req, **kw: (_ for _ in ()).throw(RuntimeError("boom"))
    request = _make_wizard_request(steps=[step_user, step_info])

    with pytest.raises(RuntimeError, match="boom"):
        wizard_views.SubmitWizard().done(request, draft=False)

    assert deleted_keys == ["cfp_submit:sess-1:tmp123"]
