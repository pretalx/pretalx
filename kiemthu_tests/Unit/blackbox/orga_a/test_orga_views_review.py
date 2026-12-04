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

from .conftest import build_request, msgs

V = "pretalx.orga.views.review."
SUBMITTED, ACCEPTED, REJECTED = SubmissionStates.SUBMITTED, SubmissionStates.ACCEPTED, SubmissionStates.REJECTED
ERR = str(phrases.base.error_saving_changes)


def _reviewer(event):
    return make_orga_user(event, is_reviewer=True, can_change_submissions=False)


def _state(sub):
    return Submission.objects.filter(pk=sub.pk).values_list("state", "pending_state").get()


def _subs(event, *states):
    return [SubmissionFactory(event=event, state=s) for s in states]


# ---------------------------- ReviewDashboard.can_accept_submissions ----------------------------


@pytest.mark.django_db
@pytest.mark.parametrize(
    "states, reviewer_only, expected",
    [
        ([SUBMITTED, ACCEPTED], False, True),
        ([SUBMITTED], True, False),
        ([ACCEPTED, REJECTED], False, False),
        ([], False, False),
        ([SUBMITTED], False, True),
        ([SUBMITTED, SUBMITTED], False, True),
    ],
    ids=[f"U376-BB-0{i}" for i in range(1, 7)],
)
def test_can_accept(event, orga, states, reviewer_only, expected):
    _subs(event, *states)
    user = _reviewer(event) if reviewer_only else orga
    view = make_view(ReviewDashboard, build_request(event, user))
    assert view.can_accept_submissions is expected


# ---------------------------- ReviewDashboard.post ----------------------------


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
@pytest.mark.parametrize(
    "make_data, n_err",
    [
        (lambda abc, d: {f"x-{abc.code}": "accept"}, 0),
        (lambda abc, d: {f"s-{abc.code}": "maybe"}, 0),
        (lambda abc, d: {"s-NOPE": "accept"}, 1),
        (lambda abc, d: {f"s-{d.code}": "reject"}, 1),
        (lambda abc, d: {}, 0),
    ],
    ids=["U055-BB-04", "U055-BB-05", "U055-BB-06", "U055-BB-07", "U055-BB-09"],
)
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


@pytest.mark.django_db
def test_U055_BB_10(event, orga, no_render):
    abc = _with_speaker(event)
    request, _ = _dash(event, orga, {f"s-{abc.code}": "accept", "s-NOPE": "accept"})
    assert _state(abc)[0] == ACCEPTED and msgs(request) == [_success(1, 0, 1)]


@pytest.mark.django_db
def test_U055_BB_11(event, orga, no_render):
    abc, ghi = _with_speaker(event), _with_speaker(event)
    request, _ = _dash(event, orga, {f"s-{abc.code}": "accept", f"s-{ghi.code}": "reject", "s-NOPE": "accept"})
    assert _state(abc)[0] == ACCEPTED and _state(ghi)[0] == REJECTED
    assert msgs(request) == [_success(1, 1, 1)]


# ---------------------------- BulkReview._build_row ----------------------------


def _bulk(event, user, method="get", data=None, headers=None):
    request = build_request(event, user, method=method, data=data, headers=headers, path="/bulk/")
    return request, make_view(BulkReview, request)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "n_extra, deactivate, state, ids_",
    [(0, False, None, 1), (0, True, "error", 0), (0, True, None, 0), (0, False, None, 1), (1, False, None, 2)],
    ids=["U377-BB-01", "U377-BB-03", "U377-BB-04", "U377-BB-05", "U377-BB-06"],
)
def test_build_row(event, orga, n_extra, deactivate, state, ids_):
    if deactivate:
        event.score_categories.update(active=False)
    for _ in range(n_extra):
        ReviewScoreCategoryFactory(event=event)
    sub = SubmissionFactory(event=event)
    _, view = _bulk(event, orga)
    form = view._build_form(sub)
    row = view._build_row(sub, form, **({"state": state} if state else {}))
    expected = [form[f"score_{c.id}"] for c in view.categories]
    assert len(expected) == ids_
    assert row == {"submission": sub, "form": form, "score_fields": expected, "state": state or "initial"}


@pytest.mark.django_db
def test_U377_BB_02(event, orga):
    t1, t2 = TrackFactory(event=event), TrackFactory(event=event)
    c2 = ReviewScoreCategoryFactory(event=event)
    c2.limit_tracks.add(t2)
    sub = SubmissionFactory(event=event, track=t1)
    c1 = event.score_categories.exclude(pk=c2.pk).get()
    _, view = _bulk(event, orga)
    form = ReviewForm(event=event, user=orga, submission=sub, categories=[c1], read_only=False, prefix=sub.code)
    row = view._build_row(sub, form, state="saved")
    expected = [form[f"score_{c1.id}"] if c.pk == c1.pk else None for c in view.categories]
    assert row["score_fields"] == expected and row["state"] == "saved"


# ---------------------------- BulkReview.post ----------------------------


@pytest.fixture
def rv(event):
    return _reviewer(event)


@pytest.fixture
def abc(event):
    return SubmissionFactory(event=event, state=SUBMITTED)


def _score(event, value):
    category = event.score_categories.get()
    return category, str(category.scores.get(value=value).id) if value is not None else "99"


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


# ---------------------------- BulkTagging.post ----------------------------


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


@pytest.mark.django_db
@pytest.mark.parametrize("tc", ["U099-BB-01", "U099-BB-08"], ids=["U099-BB-01", "U099-BB-08"])
def test_tag_add_one(event, orga, tagging, tc):
    tag, a, _ = tagging
    request, resp = _tag_post(event, orga, {"tags": tag.pk, "action": "add", f"s-{a.code}": "on"})
    assert _has(a, tag) and msgs(request) == [("success", "Added tags to 1 proposals.")]
    assert resp.status_code == 200


@pytest.mark.django_db
def test_U099_BB_02(event, orga, tagging):
    tag, a, _ = tagging
    a.tags.add(tag)
    nxt = f"/orga/event/{event.slug}/submissions/"
    data = {"tags": tag.pk, "action": "remove", f"s-{a.code}": "on"}
    request, resp = _tag_post(event, orga, data, path=f"/?next={nxt}")
    assert not _has(a, tag) and msgs(request) == [("success", "Removed tags from 1 proposals.")]
    assert resp.status_code == 302 and resp.url == nxt


@pytest.mark.django_db
@pytest.mark.parametrize("data_fn", [lambda t: {"action": "add"}, lambda t: {"tags": t.pk, "action": "toggle"}],
                         ids=["U099-BB-03", "U099-BB-04"])
def test_tag_invalid_form(event, orga, tagging, data_fn):
    tag, a, _ = tagging
    request, resp = _tag_post(event, orga, {**data_fn(tag), f"s-{a.code}": "on"})
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200 and not _has(a, tag)


@pytest.mark.django_db
@pytest.mark.parametrize("select", ["off", None], ids=["U099-BB-05", "U099-BB-07"])
def test_tag_none_selected(event, orga, tagging, select):
    tag, a, _ = tagging
    data = {"tags": tag.pk, "action": "add", **({f"s-{a.code}": select} if select else {})}
    request, resp = _tag_post(event, orga, data)
    assert msgs(request) == [("warning", "No proposals were selected.")] and resp.status_code == 200
    assert not _has(a, tag)


@pytest.mark.django_db
def test_U099_BB_06(event, orga, tagging):
    tag, a, b = tagging
    request, resp = _tag_post(event, orga, {"tags": tag.pk, "action": "add", "s-NOPE": "on"})
    assert msgs(request) == [] and resp.status_code == 200
    assert not _has(a, tag) and not _has(b, tag)


@pytest.mark.django_db
def test_U099_BB_09(event, orga, tagging):
    tag, a, b = tagging
    a.tags.add(tag)
    b.tags.add(tag)
    request, _ = _tag_post(event, orga, {"tags": tag.pk, "action": "remove", f"s-{a.code}": "on", f"s-{b.code}": "on"})
    assert not _has(a, tag) and not _has(b, tag)
    assert msgs(request) == [("success", "Removed tags from 2 proposals.")]


# ---------------------------- ReviewSubmission.qform ----------------------------


def _rs(event, user, sub, method="get", data=None, session=None):
    request = build_request(event, user, method=method, data=data)
    if session:
        request.session.update(session)
    view = make_view(ReviewSubmission, request, code=sub.code)
    view.args = ()
    return request, view


@pytest.mark.django_db
def test_U292_BB_01(event, rv, abc):
    QuestionFactory(event=event, target="reviewer")
    _, view = _rs(event, rv, abc)
    q = view.qform
    assert (q.target_type, q.event, q.speaker, q.review, q.read_only) == ("reviewer", event, rv, None, False)
    assert not q.is_bound and q.data == {} and q.files == {}


@pytest.mark.django_db
def test_U292_BB_02():
    event = EventFactory(review_phase__can_review=False)
    rv = _reviewer(event)
    sub = SubmissionFactory(event=event, state=SUBMITTED)
    question = QuestionFactory(event=event, target="reviewer")
    review = ReviewFactory(user=rv, submission=sub)
    request, view = _rs(event, rv, sub, "post", {f"question_{question.pk}": "answer"})
    q = view.qform
    assert (q.target_type, q.event, q.speaker) == ("reviewer", event, rv)
    assert q.is_bound and q.data is request.POST and q.files is request.FILES
    assert q.review == review and q.read_only is True


# ---------------------------- ReviewSubmission.form_valid ----------------------------


def _review_post(event, user, sub, extra=None):
    cat = event.score_categories.get()
    data = {f"score_{cat.id}": str(cat.scores.get(value=2).id), "text": "fine", **(extra or {})}
    request, view = _rs(event, user, sub, "post", data)
    view.set_object()
    form = view.get_form()
    assert form.is_valid(), form.errors
    return request, view, form, view.form_valid(form)


@pytest.mark.django_db
def test_U215_BB_01(event, rv, abc):
    question = QuestionFactory(event=event, target="reviewer")
    request, view, form, resp = _review_post(event, rv, abc, {f"question_{question.pk}": "yes"})
    review = Review.objects.get(user=rv, submission=abc)
    assert view.qform.review == form.instance == review
    assert review.answers.filter(question=question, answer="yes").exists()
    assert resp.status_code == 302


@pytest.mark.django_db
def test_U215_BB_02(event, abc):
    orga = make_orga_user(event, is_reviewer=True)
    tag = TagFactory(event=event)
    _, _, _, resp = _review_post(event, orga, abc, {"tags": [tag.pk]})
    assert Review.objects.filter(user=orga, submission=abc).exists()
    assert abc.tags.filter(pk=tag.pk).exists() and resp.status_code == 302


@pytest.mark.django_db
def test_U215_BB_03(event, rv, abc, mocker):
    mocker.patch.object(ReviewSubmission, "get_context_data", return_value={})
    QuestionFactory(event=event, target="reviewer", question_required="required")
    request, _, _, resp = _review_post(event, rv, abc)
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200
    assert not Review.objects.filter(submission=abc).exists()


@pytest.mark.django_db
def test_U215_BB_04(event, abc, mocker):
    orga = make_orga_user(event, is_reviewer=True)
    mocker.patch.object(ReviewSubmission, "get_context_data", return_value={})
    TagFactory(event=event)
    request, _, _, resp = _review_post(event, orga, abc, {"tags": [999999]})
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200
    assert not Review.objects.filter(submission=abc).exists()


# ---------------------------- ReviewSubmission.post ----------------------------


def _key(event):
    return f"{event.slug}_ignored_reviews"


def _rs_post(event, user, sub, data, session=None):
    request, view = _rs(event, user, sub, "post", data, session)
    return request, view.post(request)


@pytest.fixture
def two(event):
    return SubmissionFactory(event=event, state=SUBMITTED), SubmissionFactory(event=event, state=SUBMITTED)


@pytest.mark.django_db
def test_U216_BB_01(event, rv, two):
    abc, def_ = two
    _, resp = _rs_post(event, rv, abc, {"review_submit": "abstain"})
    review = Review.objects.get(user=rv, submission=abc)
    assert review.score is None and resp.status_code == 302 and resp.url == def_.orga_urls.reviews


@pytest.mark.django_db
def test_U216_BB_02(event, rv, abc):
    ReviewFactory(user=rv, submission=abc)
    request, resp = _rs_post(event, rv, abc, {"review_submit": "abstain"}, {_key(event): [abc.pk]})
    assert Review.objects.filter(user=rv, submission=abc).count() == 1
    assert request.session[_key(event)] == []
    assert msgs(request) == [("success", "You have no proposals left to review!")]
    assert resp.status_code == 302 and resp.url == event.orga_urls.reviews


def _score_data(event, value):
    cat = event.score_categories.get()
    return cat, {f"score_{cat.id}": str(cat.scores.get(value=value).id), "text": "t"}


@pytest.mark.django_db
def test_U216_BB_03(event, rv, two):
    abc, _ = two
    cat, data = _score_data(event, 2)
    review = ReviewFactory(user=rv, submission=abc)
    review.scores.add(cat.scores.get(value=1))
    _, resp = _rs_post(event, rv, abc, {**data, "review_submit": "save"})
    assert Review.objects.filter(user=rv, submission=abc).count() == 1
    assert Review.objects.get(pk=review.pk).scores.get().value == 2
    assert resp.status_code == 302 and resp.url == abc.orga_urls.reviews


@pytest.mark.django_db
@pytest.mark.parametrize("extra", [{}, {"review_submit": "save_and_next"}], ids=["U216-BB-04", "U216-BB-05"])
def test_review_save_next(event, rv, two, extra):
    abc, def_ = two
    _, data = _score_data(event, 2)
    _, resp = _rs_post(event, rv, abc, {**data, **extra})
    assert Review.objects.filter(user=rv, submission=abc).exists()
    assert resp.status_code == 302 and resp.url == def_.orga_urls.reviews


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không loại trùng pk trong ignore list", strict=True)
def test_U216_BB_06(event, rv, two):
    abc, _ = two
    request, _ = _rs_post(event, rv, abc, {"review_submit": "skip_for_now"}, {_key(event): [abc.pk]})
    assert request.session[_key(event)] == [abc.pk]


@pytest.mark.django_db
def test_U216_BB_07(event, rv, two):
    abc, def_ = two
    request, resp = _rs_post(event, rv, abc, {"review_submit": "skip_for_now"})
    assert request.session[_key(event)] == [abc.pk]
    assert resp.status_code == 302 and resp.url == def_.orga_urls.reviews


@pytest.mark.django_db
def test_U216_BB_08(event, rv, two):
    abc, def_ = two
    ghi = SubmissionFactory(event=event, state=SUBMITTED)
    request, resp = _rs_post(event, rv, abc, {"review_submit": "skip_for_now"}, {_key(event): [def_.pk]})
    assert request.session[_key(event)] == [def_.pk, abc.pk]
    assert resp.status_code == 302 and resp.url == ghi.orga_urls.reviews


# ---------------------------- ReviewAssignment.form_type ----------------------------


@pytest.mark.django_db
@pytest.mark.parametrize(
    "params, expected",
    [({"direction": "reviewer"}, "reviewer"), ({"direction": "submission"}, "submission"), ({}, "reviewer"),
     ({"direction": ""}, "reviewer"), ({"direction": "foo"}, "reviewer")],
    ids=[f"U293-BB-0{i}" for i in range(1, 6)],
)
def test_form_type(event, orga, params, expected):
    view = make_view(ReviewAssignment, build_request(event, orga, data=params))
    assert view.form_type == expected
