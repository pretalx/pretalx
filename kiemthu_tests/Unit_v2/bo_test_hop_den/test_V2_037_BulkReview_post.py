"""V2-037 (BulkReview.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): POST['_submission'], header HX-Request, ReviewForm.is_valid(), Input [self, request] → form.has_changed(), review cũ của user cho submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
def test_U171_BB_01(event, rv, abc):
    cat, score_id = _score(event, 2)
    data = {"_submission": abc.code, f"{abc.code}-score_{cat.id}": score_id, f"{abc.code}-text": "ok"}
    request, view = _bulk(event, rv, "post", data)
    resp = view.post(request)
    review = Review.objects.get(user=rv, submission=abc)
    assert review.scores.get().value == 2
    assert msgs(request) == [("success", str(phrases.base.saved))]
    assert resp.status_code == 302 and resp.url == "/bulk/"

@pytest.mark.django_db
def test_U171_BB_02(event, rv, abc, mocker):
    cat, score_id = _score(event, 1)
    review = ReviewFactory(user=rv, submission=abc, text="ok")
    review.scores.add(cat.scores.get(value=1))
    render = mocker.patch(V + "render", return_value=HttpResponse())
    save = mocker.patch("pretalx.submission.interfaces.forms.review.ReviewForm.save")
    data = {"_submission": abc.code, f"{abc.code}-score_{cat.id}": score_id, f"{abc.code}-text": "ok"}
    request, view = _bulk(event, rv, "post", data, headers={"HX-Request": "true"})
    resp = view.post(request)
    assert not save.called and Review.objects.filter(user=rv, submission=abc).count() == 1
    template, ctx = render.call_args.args[1], render.call_args.args[2]
    assert template == "orga/review/bulk.html#bulk-review-row"
    assert ctx["row"]["state"] == "saved" and ctx["row"]["submission"] == abc and resp.status_code == 200

@pytest.mark.django_db
def test_U171_BB_03(event, rv, abc):
    request, view = _bulk(event, rv, "post", {})
    resp = view.post(request)
    assert msgs(request) == [("error", ERR)] and resp.status_code == 302 and resp.url == "/bulk/"

@pytest.mark.django_db
def test_U171_BB_04(event, rv, abc):
    request, view = _bulk(event, rv, "post", {"_submission": "NOPE"}, headers={"HX-Request": "true"})
    resp = view.post(request)
    assert resp.status_code == 404 and resp.content == b"" and msgs(request) == []

@pytest.mark.django_db
def test_U171_BB_05(event, rv, abc):
    cat, _ = _score(event, None)
    request, view = _bulk(event, rv, "post", {"_submission": abc.code, f"{abc.code}-score_{cat.id}": "99"})
    resp = view.post(request)
    assert not Review.objects.filter(submission=abc).exists()
    assert msgs(request) == [("error", ERR)] and resp.status_code == 302 and resp.url == "/bulk/"

@pytest.mark.django_db
def test_U171_BB_06(event, rv, abc, mocker):
    cat, _ = _score(event, None)
    render = mocker.patch(V + "render", return_value=HttpResponse())
    data = {"_submission": abc.code, f"{abc.code}-score_{cat.id}": "99"}
    request, view = _bulk(event, rv, "post", data, headers={"HX-Request": "true"})
    resp = view.post(request)
    row = render.call_args.args[2]["row"]
    assert resp.status_code == 200 and render.call_args.args[1] == "orga/review/bulk.html#bulk-review-row"
    assert row["state"] == "error" and f"score_{cat.id}" in row["form"].errors
    assert not Review.objects.filter(submission=abc).exists()
