# U055 (ReviewDashboard.post) — Bộ test Phân hoạch
import pytest
from django.http import HttpResponse
from pretalx.common.text.phrases import phrases
from pretalx.orga.views.review import (
    BulkReview,
    BulkTagging,
    ReviewAssignment,
    ReviewDashboard,
    ReviewSubmission,
)
from pretalx.submission.interfaces.forms.review import ReviewForm
from pretalx.submission.models import Review, Submission, SubmissionStates
from tests.factories import (
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    ReviewScoreCategoryFactory,
    SpeakerFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
)
from tests.utils import make_orga_user, make_view
import json
from django.contrib.messages.storage.fallback import FallbackStorage
from django.test import RequestFactory
from tests.factories import EventFactory
from tests.utils import SimpleSession, make_orga_user


_rf = RequestFactory()

def build_request(event, user, method="get", data=None, body=None, path="/", headers=None):
    """Request kèm session + message storage; body (dict/str) -> gửi dạng JSON thô."""
    kw = {"headers": headers} if headers else {}
    if body is not None:
        raw = body if isinstance(body, str) else json.dumps(body)
        request = getattr(_rf, method)(path, data=raw, content_type="application/json", **kw)
    else:
        request = getattr(_rf, method)(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = SimpleSession()
    request._messages = FallbackStorage(request)
    return request

def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]

@pytest.fixture
def event():
    return EventFactory()

@pytest.fixture
def orga(event):
    return make_orga_user(event)


V = "pretalx.orga.views.review."

SUBMITTED, ACCEPTED, REJECTED = SubmissionStates.SUBMITTED, SubmissionStates.ACCEPTED, SubmissionStates.REJECTED

ERR = str(phrases.base.error_saving_changes)

def _reviewer(event):
    return make_orga_user(event, is_reviewer=True, can_change_submissions=False)

def _state(sub):
    return Submission.objects.filter(pk=sub.pk).values_list("state", "pending_state").get()

def _subs(event, *states):
    return [SubmissionFactory(event=event, state=s) for s in states]

@pytest.fixture
def no_render(mocker):
    mocker.patch.object(ReviewDashboard, "get_context_data", return_value={})

def _dash(event, user, data):
    request = build_request(event, user, method="post", data=data)
    resp = make_view(ReviewDashboard, request).post(request)
    return request, resp

def _with_speaker(event, state=SUBMITTED, speaker=None):
    sub = SubmissionFactory(event=event, state=state)
    sub.speakers.add(speaker or SpeakerFactory(event=event))
    return sub

def _unable(n):
    return ("error", f"We were unable to change the state of all {n} proposals.")

def _success(a, r, err=0):
    text = f"Success! {a} proposals were accepted, {r} proposals were rejected."
    if err:
        text += f" We were unable to change the state of {err} proposals."
    return ("success", text)

def _bulk(event, user, method="get", data=None, headers=None):
    request = build_request(event, user, method=method, data=data, headers=headers, path="/bulk/")
    return request, make_view(BulkReview, request)

@pytest.fixture
def rv(event):
    return _reviewer(event)

@pytest.fixture
def abc(event):
    return SubmissionFactory(event=event, state=SUBMITTED)

def _score(event, value):
    category = event.score_categories.get()
    return category, str(category.scores.get(value=value).id) if value is not None else "99"

@pytest.fixture
def tagging(event, mocker):
    mocker.patch.object(BulkTagging, "get_context_data", return_value={})
    tag = TagFactory(event=event)
    a, b = _subs(event, SUBMITTED, SUBMITTED)
    return tag, a, b

def _tag_post(event, orga, data, path="/"):
    request = build_request(event, orga, method="post", data=data, path=path)
    return request, make_view(BulkTagging, request).post(request)

def _has(sub, tag):
    return sub.tags.filter(pk=tag.pk).exists()

def _rs(event, user, sub, method="get", data=None, session=None):
    request = build_request(event, user, method=method, data=data)
    if session:
        request.session.update(session)
    view = make_view(ReviewSubmission, request, code=sub.code)
    view.args = ()
    return request, view

def _review_post(event, user, sub, extra=None):
    cat = event.score_categories.get()
    data = {f"score_{cat.id}": str(cat.scores.get(value=2).id), "text": "fine", **(extra or {})}
    request, view = _rs(event, user, sub, "post", data)
    view.set_object()
    form = view.get_form()
    assert form.is_valid(), form.errors
    return request, view, form, view.form_valid(form)

def _key(event):
    return f"{event.slug}_ignored_reviews"

def _rs_post(event, user, sub, data, session=None):
    request, view = _rs(event, user, sub, "post", data, session)
    return request, view.post(request)

@pytest.fixture
def two(event):
    return SubmissionFactory(event=event, state=SUBMITTED), SubmissionFactory(event=event, state=SUBMITTED)

def _score_data(event, value):
    cat = event.score_categories.get()
    return cat, {f"score_{cat.id}": str(cat.scores.get(value=value).id), "text": "t"}


@pytest.mark.django_db
def test_U055_BB_01(event, orga, no_render):
    abc = _with_speaker(event)
    request, resp = _dash(event, orga, {f"s-{abc.code}": "accept"})
    assert _state(abc)[0] == ACCEPTED
    assert msgs(request) == [_success(1, 0)] and resp.status_code == 200


@pytest.mark.django_db
def test_U055_BB_02(event, orga, no_render):
    anna = SpeakerFactory(event=event, user=None, name="Anna")
    abc, ghi = _with_speaker(event, speaker=anna), _with_speaker(event, speaker=anna)
    request, _ = _dash(event, orga, {f"s-{abc.code}": "reject", f"s-{ghi.code}": "reject"})
    assert _state(abc)[0] == _state(ghi)[0] == REJECTED
    assert msgs(request) == [
        ("warning", "The following speakers have no account and were not emailed automatically: Anna"),
        _success(0, 2),
    ]


@pytest.mark.django_db
def test_U055_BB_03(event, orga, no_render):
    abc = _with_speaker(event, speaker=SpeakerFactory(event=event, user=None, name="Anna"))
    request, _ = _dash(event, orga, {"pending": "on", f"s-{abc.code}": "accept"})
    assert _state(abc) == (SUBMITTED, ACCEPTED)
    assert msgs(request) == [_success(1, 0)]


@pytest.mark.django_db
@pytest.mark.parametrize('make_data, n_err', [(lambda abc, d: {f'x-{abc.code}': 'accept'}, 0), (lambda abc, d: {f's-{abc.code}': 'maybe'}, 0), (lambda abc, d: {'s-NOPE': 'accept'}, 1), (lambda abc, d: {f's-{d.code}': 'reject'}, 1)], ids=['U055-BB-04', 'U055-BB-05', 'U055-BB-06', 'U055-BB-07'])
def test_dashboard_nothing_changed(event, orga, no_render, make_data, n_err):
    abc = _with_speaker(event)
    accepted = _with_speaker(event, state=ACCEPTED)
    request, resp = _dash(event, orga, make_data(abc, accepted))
    assert _state(abc)[0] == SUBMITTED and _state(accepted)[0] == ACCEPTED
    assert msgs(request) == [_unable(n_err)] and resp.status_code == 200


@pytest.mark.django_db
def test_U055_BB_08(event, no_render):
    abc = _with_speaker(event)
    request, _ = _dash(event, _reviewer(event), {f"s-{abc.code}": "accept"})
    assert _state(abc)[0] == SUBMITTED and msgs(request) == [_unable(1)]
