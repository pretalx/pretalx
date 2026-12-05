# U215 (ReviewSubmission.form_valid) — Bộ test Hộp trắng (C2)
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
