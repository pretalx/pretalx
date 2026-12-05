# U040 (SubmitWizard.done) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.cache import cache
from django.http import Http404, HttpResponse
from django.test import RequestFactory
from django.urls import reverse
from django.utils.timezone import now
from pretalx.cfp.views import wizard
from pretalx.cfp.views.wizard import SubmitWizard
from pretalx.submission.domain.cfp import submission_limit_message
from tests.factories import (
    EventFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmitterAccessCodeFactory,
    UserFactory,
)
from tests.utils import make_view


RF = RequestFactory()

TMPID = "t1"

class _Session(dict):
    session_key = "sk"
    modified = False

class FakeStep:
    """Step giả: chỉ cung cấp các hook mà SubmitWizard gọi tới."""

    def __init__(self, identifier, applicable=True, completed=True, has_next=False, csp=None):
        self.identifier = identifier
        self.applicable, self.completed = applicable, completed
        self.has_next, self.csp = has_next, csp
        self.get = MagicMock(return_value=HttpResponse(f"get {identifier}"))
        self.post = MagicMock(return_value=HttpResponse(f"post {identifier}", status=302))
        self.done = MagicMock(side_effect=self._done)

    def _done(self, request, draft=False):
        if self.identifier == "info":
            request.submission = SimpleNamespace(code="NEW1")

    def is_applicable(self, request):
        return self.applicable

    def is_completed(self, request):
        return self.completed

    def get_next_applicable(self, request):
        return self.has_next

    def get_step_url(self, request, query=None):
        return f"/step/{self.identifier}/" + ("?draft=1" if query else "")

    def get_csp_update(self, request):
        return self.csp

def _steps(**overrides):
    steps = [FakeStep(i) for i in ("info", "questions", "user", "profile")]
    for step in steps:
        for key, value in overrides.get(step.identifier, {}).items():
            setattr(step, key, value)
    return steps

def _setup(steps=None, user=None, method="get", data=None, query="", open_cfp=True):
    event = EventFactory()
    if not open_cfp:
        event.cfp.deadline = now() - dt.timedelta(days=1)
        event.cfp.save()
    steps = steps if steps is not None else _steps()
    event.cfp_flow = SimpleNamespace(steps=steps, steps_dict={s.identifier: s for s in steps})
    request = getattr(RF, method)("/submit/" + query, data or {})
    request.event = event
    request.user = user or UserFactory()
    request.session = _Session()
    request.resolver_match = SimpleNamespace(kwargs={"tmpid": TMPID})
    view = make_view(SubmitWizard, request)
    return view, request, event, steps

@pytest.fixture
def msgs(mocker):
    return mocker.patch.object(wizard, "messages")

def _dispatch(view, request, step="info"):
    return view.dispatch(request, step=step, tmpid=TMPID)

def _with_limit(event, user):
    event.cfp.settings["submission_limit"] = 1
    event.cfp.save()
    SubmissionFactory(event=event, state="submitted").speakers.add(
        SpeakerFactory(user=user, event=event)
    )

LOCK = f"cfp_submit:sk:{TMPID}"

@pytest.fixture(autouse=True)
def _clear_lock():
    cache.delete(LOCK)
    yield
    cache.delete(LOCK)


@pytest.mark.django_db
def test_U040_BB_01(msgs, mocker):
    view, request, event, steps = _setup()
    order = MagicMock()
    for step in steps:
        order.attach_mock(step.done, step.identifier)
    add = mocker.spy(wizard.cache, "add")
    resp = view.done(request)
    assert order.mock_calls[0] == mocker.call.user(request)
    for step in steps:
        if step.identifier != "user":
            step.done.assert_called_once_with(request, draft=False)
    assert request.session["cfp"][TMPID]["code"] == "NEW1"
    assert resp.url == event.urls.user_submissions
    add.assert_called_once_with(LOCK, True, timeout=60)
    assert cache.get(LOCK) is True


@pytest.mark.django_db
def test_U040_BB_02(msgs):
    view, request, event, steps = _setup()
    resp = view.done(request, draft=True)
    assert cache.get(LOCK) is None
    steps[0].done.assert_called_once_with(request, draft=True)
    assert resp.url == event.urls.user_submissions


@pytest.mark.django_db
def test_U040_BB_03(msgs):
    view, request, event, steps = _setup()
    sub = SubmissionFactory(event=event, code="ABC", state="submitted")
    sub.speakers.add(SpeakerFactory(user=request.user, event=event))
    request.session["cfp"] = {TMPID: {"code": "ABC", "data": {}, "initial": {}, "files": {}}}
    resp = view.done(request)
    assert resp.url == event.urls.user_submissions
    assert all(not s.done.called for s in steps)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "draft, url", [(False, "/step/profile/"), (True, "/step/profile/?draft=1")],
    ids=["U040-BB-04", "U040-BB-05"],
)
def test_done_incomplete_step(draft, url, msgs):
    view, request, _, _ = _setup(_steps(profile={"completed": False}))
    resp = view.done(request, draft=draft)
    assert resp.url == url


@pytest.mark.django_db
def test_U040_BB_06(msgs):
    view, request, event, steps = _setup()
    cache.set(LOCK, True, 60)
    resp = view.done(request)
    assert resp.url == event.urls.user_submissions
    assert all(not s.done.called for s in steps)


@pytest.mark.django_db
def test_U040_BB_07(msgs):
    view, request, event, steps = _setup()
    _with_limit(event, request.user)
    view.done(request)
    msgs.error.assert_called_once_with(request, submission_limit_message(event, request.user))
    assert cache.get(LOCK) is None
    steps[0].done.assert_called_once_with(request, draft=True)


@pytest.mark.django_db
def test_U040_BB_08(msgs, mocker):
    steps = _steps()
    steps[0].done = MagicMock(side_effect=RuntimeError("boom"))
    view, request, _, _ = _setup(steps)
    delete = mocker.spy(wizard.cache, "delete")
    with pytest.raises(RuntimeError):
        view.done(request)
    delete.assert_called_once_with(LOCK)
