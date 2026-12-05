# V2-121 (ReviewAssignment.get_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_forms(monkeypatch):
    monkeypatch.setattr(
        review_views,
        "ReviewerForProposalForm",
        lambda *args, **kwargs: ("ReviewerForProposalForm", args, kwargs),
    )
    monkeypatch.setattr(
        review_views,
        "ProposalForReviewerForm",
        lambda *args, **kwargs: ("ProposalForReviewerForm", args, kwargs),
    )


def _make_view(form_type, method, post=None):
    event = SimpleNamespace(
        submissions=SimpleNamespace(filter=lambda **kw: ("sub_qs", kw)),
        reviewers=SimpleNamespace(filter=lambda **kw: ("rev_qs", kw)),
    )
    request = SimpleNamespace(
        method=method, POST=post or {}, FILES={"file": "bin"}, event=event
    )
    return SimpleNamespace(
        form_type=form_type, request=request, review_mapping={"x": 1}
    )


def test_c2_submission_non_htmx_get(monkeypatch, stub_forms):
    """Phủ nhánh L893→L894 (Đúng) và L898→L908 (Sai), method != POST."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view = _make_view("submission", "GET")
    name, args, kwargs = ReviewAssignment.get_form(view)
    assert name == "ReviewerForProposalForm"
    assert args == (None,)
    assert kwargs["files"] is None
    assert "submissions" not in kwargs


def test_c2_reviewer_non_htmx_post(monkeypatch, stub_forms):
    """Phủ nhánh L893→L896 (Sai) và L898→L908 (Sai), method == POST."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view = _make_view("reviewer", "POST", post={"k": "v"})
    name, args, kwargs = ReviewAssignment.get_form(view)
    assert name == "ProposalForReviewerForm"
    assert args == ({"k": "v"},)
    assert kwargs["files"] == {"file": "bin"}
    assert "reviewers" not in kwargs


def test_c2_submission_htmx(monkeypatch, stub_forms):
    """Phủ nhánh L893→L894 (Đúng), L898→L899 (Đúng), L900→L901 (Đúng)."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view = _make_view("submission", "POST", post={"_field": "ABC"})
    name, _, kwargs = ReviewAssignment.get_form(view)
    assert name == "ReviewerForProposalForm"
    assert kwargs["submissions"] == ("sub_qs", {"code": "ABC"})


def test_c2_reviewer_htmx(monkeypatch, stub_forms):
    """Phủ nhánh L893→L896 (Sai), L898→L899 (Đúng), L900→L905 (Sai)."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view = _make_view("reviewer", "POST", post={"_field": "XYZ"})
    name, _, kwargs = ReviewAssignment.get_form(view)
    assert name == "ProposalForReviewerForm"
    assert kwargs["reviewers"] == ("rev_qs", {"code": "XYZ"})
