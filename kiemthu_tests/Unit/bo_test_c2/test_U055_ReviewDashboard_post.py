# U055 (ReviewDashboard.post) — Bộ test Hộp trắng (C2)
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
