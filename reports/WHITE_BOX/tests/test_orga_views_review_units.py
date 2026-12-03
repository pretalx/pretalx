from types import SimpleNamespace

import pytest
from django.db import transaction
from django.test import RequestFactory

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import (
    BulkReview,
    BulkTagging,
    ReviewAssignment,
    ReviewDashboard,
    ReviewSubmission,
)

pytestmark = pytest.mark.unit


@pytest.fixture
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)


def _patch_super_method(monkeypatch, cls, method_name, replacement):
    for base in cls.__mro__[1:]:
        if method_name in base.__dict__:
            monkeypatch.setattr(base, method_name, replacement)
            return
    raise AssertionError(f"{method_name} not found in MRO of {cls.__name__}")


@pytest.mark.parametrize(
    ("has_submitted", "has_perm", "expected"),
    (
        (False, True, False),
        (True, False, False),
        (True, True, True),
    ),
)
def test_review_dashboard_can_accept_submissions(has_submitted, has_perm, expected):
    view = ReviewDashboard()
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            submissions=SimpleNamespace(
                filter=lambda **kwargs: SimpleNamespace(exists=lambda: has_submitted)
            )
        ),
        user=SimpleNamespace(has_perm=lambda perm, obj: has_perm),
    )

    assert view.can_accept_submissions is expected


def _make_dashboard_submission(code, *, speakers=()):
    return SimpleNamespace(
        code=code,
        speakers=SimpleNamespace(all=lambda: list(speakers)),
    )


class _DummySubmissionQuery:
    def __init__(self, mapping):
        self._mapping = mapping

    def filter(self, **kwargs):
        return self

    def with_display_data(self):
        return self

    def with_sorted_speakers(self):
        return self

    def get(self, *, code):
        if code == "VALERR":
            raise ValueError("bad code")
        if code not in self._mapping:
            raise review_views.Submission.DoesNotExist()
        return self._mapping[code]


def test_review_dashboard_post_pending_and_error_mix(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post(
        "/orga/review/",
        {
            "ignore": "accept",
            "s-bad": "invalid",
            "s-MISS": "accept",
            "s-VALERR": "reject",
            "s-NOPERM": "accept",
            "s-OK1": "accept",
            "s-OK2": "reject",
        },
    )
    sub_noperm = _make_dashboard_submission("NOPERM")
    sub_ok1 = _make_dashboard_submission("OK1")
    sub_ok2 = _make_dashboard_submission("OK2")
    request.event = SimpleNamespace(
        submissions=_DummySubmissionQuery(
            {"NOPERM": sub_noperm, "OK1": sub_ok1, "OK2": sub_ok2}
        )
    )
    request.user = SimpleNamespace(
        has_perm=lambda perm, obj: obj is not sub_noperm
    )

    view = ReviewDashboard()
    view.get_pending = lambda req: True
    pending_calls = []
    success_msgs = []
    monkeypatch.setattr(
        review_views,
        "set_pending_state",
        lambda sub, state: pending_calls.append((sub.code, state)),
    )
    monkeypatch.setattr(
        review_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )
    _patch_super_method(
        monkeypatch, ReviewDashboard, "get", lambda self, req, *a, **kw: "get-ok"
    )

    result = view.post(request)

    assert result == "get-ok"
    assert pending_calls == [
        ("OK1", review_views.SubmissionStates.ACCEPTED),
        ("OK2", review_views.SubmissionStates.REJECTED),
    ]
    assert "1 proposals were accepted, 1 proposals were rejected." in success_msgs[0]
    assert "unable to change the state of 3 proposals" in success_msgs[0]


def test_review_dashboard_post_non_pending_warns_unmailed_speakers(
    monkeypatch, noop_atomic
):
    rf = RequestFactory()
    request = rf.post("/orga/review/", {"s-S1": "accept"})
    spk_no_user = SimpleNamespace(
        pk=10, user_id=None, get_display_name=lambda: "Guest"
    )
    spk_with_user = SimpleNamespace(
        pk=11, user_id=5, get_display_name=lambda: "Member"
    )
    sub = _make_dashboard_submission("S1", speakers=[spk_no_user, spk_with_user])
    request.event = SimpleNamespace(submissions=_DummySubmissionQuery({"S1": sub}))
    request.user = SimpleNamespace(has_perm=lambda perm, obj: True)

    view = ReviewDashboard()
    view.get_pending = lambda req: False
    state_calls = []
    warning_msgs = []
    success_msgs = []
    monkeypatch.setattr(
        review_views,
        "set_submission_state",
        lambda s, st, **kw: state_calls.append((s.code, st, kw)),
    )
    monkeypatch.setattr(
        review_views.messages,
        "warning",
        lambda req, msg: warning_msgs.append(str(msg)),
    )
    monkeypatch.setattr(
        review_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )
    _patch_super_method(
        monkeypatch, ReviewDashboard, "get", lambda self, req, *a, **kw: "get-ok"
    )

    result = view.post(request)

    assert result == "get-ok"
    assert state_calls == [
        (
            "S1",
            review_views.SubmissionStates.ACCEPTED,
            {"person": request.user, "orga": True},
        )
    ]
    assert "Guest" in warning_msgs[0]
    assert "Member" not in warning_msgs[0]
    assert "unable to change" not in success_msgs[0]


def test_review_dashboard_post_all_failed(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/", {"s-MISS": "accept"})
    request.event = SimpleNamespace(submissions=_DummySubmissionQuery({}))
    request.user = SimpleNamespace(has_perm=lambda perm, obj: True)

    view = ReviewDashboard()
    view.get_pending = lambda req: False
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages,
        "error",
        lambda req, msg: error_msgs.append(str(msg)),
    )
    _patch_super_method(
        monkeypatch, ReviewDashboard, "get", lambda self, req, *a, **kw: "get-err"
    )

    result = view.post(request)

    assert result == "get-err"
    assert "all 1 proposals" in error_msgs[0]


def test_bulk_review_build_row():
    view = BulkReview()
    view.categories = ["c1", "c2"]
    submission = SimpleNamespace(code="S1")
    form = SimpleNamespace(get_score_field=lambda cat: f"field-{cat}")

    row = view._build_row(submission, form, state="saved")

    assert row == {
        "submission": submission,
        "form": form,
        "score_fields": ["field-c1", "field-c2"],
        "state": "saved",
    }


def _make_bulk_review_view(submission, *, htmx=False, categories=()):
    rf = RequestFactory()
    headers = {"HTTP_HX_REQUEST": "true"} if htmx else {}
    request = rf.post(
        "/orga/review/bulk/",
        {"_submission": submission.code if submission else "NONE"},
        **headers,
    )
    request.user = SimpleNamespace(pk=1)
    request.event = SimpleNamespace(
        reviews=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                prefetch_related=lambda *a: SimpleNamespace(first=lambda: None)
            )
        )
    )
    view = BulkReview()
    view.request = request
    view.categories = list(categories)
    view.can_view_speakers = True
    view.submissions = SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(first=lambda: submission)
    )
    return view, request


def test_bulk_review_post_missing_submission_htmx(monkeypatch, noop_atomic):
    view, request = _make_bulk_review_view(None, htmx=True)
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)

    response = view.post(request)

    assert response.status_code == 404


def test_bulk_review_post_missing_submission_non_htmx(monkeypatch, noop_atomic):
    view, request = _make_bulk_review_view(None, htmx=False)
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )

    response = view.post(request)

    assert len(error_msgs) == 1
    assert response.status_code == 302
    assert response.url == "/orga/review/bulk/"


@pytest.mark.parametrize("has_changed", (True, False))
def test_bulk_review_post_valid_htmx(monkeypatch, noop_atomic, has_changed):
    submission = SimpleNamespace(code="S1")
    view, request = _make_bulk_review_view(submission, htmx=True)
    saved = []
    form = SimpleNamespace(
        is_valid=lambda: True,
        has_changed=lambda: has_changed,
        save=lambda: saved.append(True),
    )
    view._build_form = lambda sub, instance=None, bind_data=False: form
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    rendered = []
    monkeypatch.setattr(
        review_views,
        "render",
        lambda req, tpl, ctx: (rendered.append((tpl, ctx)), "htmx-row")[1],
    )

    result = view.post(request)

    assert result == "htmx-row"
    assert saved == ([True] if has_changed else [])
    assert rendered[0][1]["row"]["state"] == "saved"


def test_bulk_review_post_valid_non_htmx(monkeypatch, noop_atomic):
    submission = SimpleNamespace(code="S1")
    view, request = _make_bulk_review_view(submission, htmx=False)
    form = SimpleNamespace(
        is_valid=lambda: True,
        has_changed=lambda: False,
        save=lambda: None,
    )
    view._build_form = lambda sub, instance=None, bind_data=False: form
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    success_msgs = []
    monkeypatch.setattr(
        review_views.messages, "success", lambda req, msg: success_msgs.append(msg)
    )

    response = view.post(request)

    assert len(success_msgs) == 1
    assert response.status_code == 302


def test_bulk_review_post_invalid_htmx_and_non_htmx(monkeypatch, noop_atomic):
    submission = SimpleNamespace(code="S1")
    form = SimpleNamespace(is_valid=lambda: False)

    view_htmx, req_htmx = _make_bulk_review_view(submission, htmx=True)
    view_htmx._build_form = lambda sub, instance=None, bind_data=False: form
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    rendered = []
    monkeypatch.setattr(
        review_views,
        "render",
        lambda req, tpl, ctx: (rendered.append(ctx), "err-row")[1],
    )
    assert view_htmx.post(req_htmx) == "err-row"
    assert rendered[0]["row"]["state"] == "error"

    view_std, req_std = _make_bulk_review_view(submission, htmx=False)
    view_std._build_form = lambda sub, instance=None, bind_data=False: form
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )
    response = view_std.post(req_std)
    assert len(error_msgs) == 1
    assert response.status_code == 302


def test_bulk_tagging_post_invalid_form(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/")
    view = BulkTagging()
    view.tag_form = SimpleNamespace(is_valid=lambda: False)
    view.get = lambda req, *a, **kw: "get-invalid"
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )

    assert view.post(request) == "get-invalid"
    assert len(error_msgs) == 1


def test_bulk_tagging_post_no_submissions_selected(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/", {"other": "on", "s-A": "off"})
    view = BulkTagging()
    view.tag_form = SimpleNamespace(
        is_valid=lambda: True,
        cleaned_data={"tags": ["t1"], "action": "add"},
    )
    view.get = lambda req, *a, **kw: "get-empty"
    warning_msgs = []
    monkeypatch.setattr(
        review_views.messages, "warning", lambda req, msg: warning_msgs.append(msg)
    )

    assert view.post(request) == "get-empty"
    assert len(warning_msgs) == 1


@pytest.mark.parametrize("action", ("add", "remove"))
def test_bulk_tagging_post_applies_tags_and_redirects_or_renders(
    monkeypatch, noop_atomic, action
):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/", {"s-S1": "on"})
    added = []
    removed = []
    sub = SimpleNamespace(
        tags=SimpleNamespace(
            add=lambda *t: added.extend(t),
            remove=lambda *t: removed.extend(t),
        )
    )
    view = BulkTagging()
    view.tag_form = SimpleNamespace(
        is_valid=lambda: True,
        cleaned_data={"tags": ["t1"], "action": action},
    )
    view.submissions = SimpleNamespace(filter=lambda **kw: [sub])
    view.get = lambda req, *a, **kw: "get-done"
    success_msgs = []
    monkeypatch.setattr(
        review_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )
    monkeypatch.setattr(
        review_views,
        "get_next_url",
        lambda req: "/orga/next/" if action == "add" else None,
    )

    result = view.post(request)

    if action == "add":
        assert added == ["t1"]
        assert "Added tags to 1 proposals." in success_msgs[0]
        assert result.status_code == 302
        assert result.url == "/orga/next/"
    else:
        assert removed == ["t1"]
        assert "Removed tags from 1 proposals." in success_msgs[0]
        assert result == "get-done"


def test_bulk_tagging_post_zero_matching_submissions(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/", {"s-MISSING": "on"})
    view = BulkTagging()
    view.tag_form = SimpleNamespace(
        is_valid=lambda: True,
        cleaned_data={"tags": ["t1"], "action": "add"},
    )
    view.submissions = SimpleNamespace(filter=lambda **kw: [])
    view.get = lambda req, *a, **kw: "get-zero"
    success_msgs = []
    monkeypatch.setattr(
        review_views.messages, "success", lambda req, msg: success_msgs.append(msg)
    )
    monkeypatch.setattr(review_views, "get_next_url", lambda req: None)

    assert view.post(request) == "get-zero"
    assert success_msgs == []


@pytest.mark.parametrize("method", ("POST", "GET"))
def test_review_submission_qform(monkeypatch, method):
    rf = RequestFactory()
    request = (
        rf.post("/orga/review/S1/", {"q": "1"})
        if method == "POST"
        else rf.get("/orga/review/S1/")
    )
    request.event = SimpleNamespace(pk=1)
    request.user = SimpleNamespace(pk=2)
    view = ReviewSubmission()
    view.request = request
    view.object = SimpleNamespace(pk=3)
    view.read_only = False

    captured = {}
    monkeypatch.setattr(
        review_views,
        "QuestionsForm",
        lambda **kwargs: (captured.update(kwargs), "qform-obj")[1],
    )

    assert view.qform == "qform-obj"
    assert captured["target"] == "reviewer"
    assert captured["data"] == (request.POST if method == "POST" else None)
    assert captured["files"] == (request.FILES if method == "POST" else None)


def test_review_submission_form_valid_invalid_qform(monkeypatch):
    view = ReviewSubmission()
    view.request = SimpleNamespace()
    view.qform = SimpleNamespace(is_valid=lambda: False)
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )
    _patch_super_method(
        monkeypatch, ReviewSubmission, "form_invalid", lambda self, f: ("invalid", f)
    )
    form = SimpleNamespace()

    assert view.form_valid(form) == ("invalid", form)
    assert len(error_msgs) == 1


def test_review_submission_form_valid_invalid_tags_form(monkeypatch):
    view = ReviewSubmission()
    view.request = SimpleNamespace()
    view.qform = SimpleNamespace(is_valid=lambda: True)
    view.tags_form = SimpleNamespace(is_valid=lambda: False)
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )
    _patch_super_method(
        monkeypatch, ReviewSubmission, "form_invalid", lambda self, f: ("invalid", f)
    )
    form = SimpleNamespace()

    assert view.form_valid(form) == ("invalid", form)
    assert len(error_msgs) == 1


@pytest.mark.parametrize("has_tags_form", (True, False))
def test_review_submission_form_valid_saves_qform_and_optional_tags(
    monkeypatch, has_tags_form
):
    saved = []
    view = ReviewSubmission()
    view.request = SimpleNamespace()
    view.qform = SimpleNamespace(
        is_valid=lambda: True,
        review=None,
        save=lambda: saved.append("qform"),
    )
    view.tags_form = (
        SimpleNamespace(is_valid=lambda: True, save=lambda: saved.append("tags"))
        if has_tags_form
        else None
    )
    _patch_super_method(
        monkeypatch, ReviewSubmission, "form_valid", lambda self, f: "super-valid"
    )
    form = SimpleNamespace(instance=SimpleNamespace(pk=77))

    result = view.form_valid(form)

    assert result == "super-valid"
    assert view.qform.review is form.instance
    assert saved == (["qform", "tags"] if has_tags_form else ["qform"])


def test_review_submission_post_abstain(monkeypatch):
    rf = RequestFactory()
    request = rf.post("/orga/review/S1/", {"review_submit": "abstain"})
    request.user = SimpleNamespace(pk=1)
    view = ReviewSubmission()
    view.request = request
    view.submission = SimpleNamespace(pk=10)
    view.get_success_url = lambda: "/orga/review/next/"
    calls = []
    monkeypatch.setattr(
        review_views.Review,
        "objects",
        SimpleNamespace(
            get_or_create=lambda **kw: calls.append(kw),
        ),
    )

    response = view.post(request)

    assert calls == [{"user": request.user, "submission": view.submission}]
    assert response.status_code == 302
    assert response.url == "/orga/review/next/"


def test_review_submission_post_skip_for_now():
    rf = RequestFactory()
    request = rf.post("/orga/review/S1/", {"review_submit": "skip_for_now"})
    request.event = SimpleNamespace(slug="conf")
    request.session = {}
    view = ReviewSubmission()
    view.request = request
    view.submission = SimpleNamespace(pk=42)
    view.get_success_url = lambda: "/orga/review/next/"

    response = view.post(request)

    assert request.session["conf_ignored_reviews"] == [42]
    assert response.status_code == 302
    assert response.url == "/orga/review/next/"


def test_review_submission_post_delegates_to_super(monkeypatch):
    rf = RequestFactory()
    request = rf.post("/orga/review/S1/", {"review_submit": "save"})
    view = ReviewSubmission()
    view.request = request
    _patch_super_method(
        monkeypatch, ReviewSubmission, "post", lambda self, req, *a, **kw: "super-post"
    )

    assert view.post(request) == "super-post"


@pytest.mark.parametrize(
    ("direction", "expected"),
    (
        (None, "reviewer"),
        ("invalid", "reviewer"),
        ("reviewer", "reviewer"),
        ("submission", "submission"),
    ),
)
def test_review_assignment_form_type(direction, expected):
    rf = RequestFactory()
    params = {"direction": direction} if direction is not None else {}
    view = ReviewAssignment()
    view.request = rf.get("/orga/review/assign/", params)

    assert view.form_type == expected
