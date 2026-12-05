"""V2-121 (ReviewAssignment.get_form) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.form_type`, `self.request` (HTMX), `self.request.method` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-121 (ReviewAssignment.get_form) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit


def _make_view(form_type="submission", method="GET", post=None, files=None):
    sub_calls = []
    rev_calls = []
    event = SimpleNamespace(
        submissions=SimpleNamespace(
            filter=lambda **kw: (sub_calls.append(kw), f"SUB_QS:{kw['code']}")[1]
        ),
        reviewers=SimpleNamespace(
            filter=lambda **kw: (rev_calls.append(kw), f"REV_QS:{kw['code']}")[1]
        ),
    )
    request = SimpleNamespace(
        method=method,
        POST=post if post is not None else {},
        FILES=files if files is not None else {},
        event=event,
    )
    view = SimpleNamespace(
        form_type=form_type,
        request=request,
        review_mapping={"m": 1},
    )
    return view, sub_calls, rev_calls


@pytest.fixture
def stub_forms(monkeypatch):
    def make_form(tag):
        def _factory(*args, **kwargs):
            return {"form": tag, "args": args, "kwargs": kwargs}

        return _factory

    monkeypatch.setattr(
        review_views, "ReviewerForProposalForm", make_form("ReviewerForProposalForm")
    )
    monkeypatch.setattr(
        review_views, "ProposalForReviewerForm", make_form("ProposalForReviewerForm")
    )


def test_V2_121_BB_01(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view, sub_calls, rev_calls = _make_view(form_type="submission", method="GET")
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ReviewerForProposalForm"
    assert res["args"] == (None,)
    assert res["kwargs"] == {
        "files": None,
        "event": view.request.event,
        "prefix": "submission",
        "review_mapping": {"m": 1},
    }
    assert sub_calls == [] and rev_calls == []


def test_V2_121_BB_02(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view, sub_calls, rev_calls = _make_view(
        form_type="reviewer", method="POST", post={"a": "1"}, files={"f": "x"}
    )
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ProposalForReviewerForm"
    assert res["args"] == ({"a": "1"},)
    assert res["kwargs"]["files"] == {"f": "x"}
    assert res["kwargs"]["prefix"] == "reviewer"
    assert "reviewers" not in res["kwargs"]
    assert sub_calls == [] and rev_calls == []


def test_V2_121_BB_03(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view, sub_calls, rev_calls = _make_view(
        form_type="submission", method="POST", post={"_field": "SUB1"}
    )
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ReviewerForProposalForm"
    assert sub_calls == [{"code": "SUB1"}]
    assert rev_calls == []
    assert res["kwargs"]["submissions"] == "SUB_QS:SUB1"


def test_V2_121_BB_04(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view, sub_calls, rev_calls = _make_view(
        form_type="reviewer", method="POST", post={"_field": "REV1"}
    )
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ProposalForReviewerForm"
    assert rev_calls == [{"code": "REV1"}]
    assert sub_calls == []
    assert res["kwargs"]["reviewers"] == "REV_QS:REV1"


def test_V2_121_BB_05(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view, sub_calls, _ = _make_view(form_type="submission", method="GET", post={})
    res = ReviewAssignment.get_form(view)
    assert res["args"] == (None,)
    assert res["kwargs"]["files"] is None
    assert sub_calls == [{"code": ""}]
    assert res["kwargs"]["submissions"] == "SUB_QS:"
