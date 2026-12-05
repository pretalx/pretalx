"""V2-382 (delete_review) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `review.answers.all()`, `person` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import review as review_mod
from pretalx.submission.domain.review import delete_review


def test_V2_382_BB_01_no_answers_default_person(monkeypatch):
    monkeypatch.setattr(review_mod.transaction, "atomic", nullcontext)
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[])),
        delete=MagicMock(),
    )

    assert delete_review(review) is None
    review.delete.assert_called_once_with(log_kwargs={"person": None, "orga": True})


def test_V2_382_BB_02_with_answers_and_person(monkeypatch):
    monkeypatch.setattr(review_mod.transaction, "atomic", nullcontext)
    order = []
    a1 = SimpleNamespace(
        delete=MagicMock(side_effect=lambda **kw: order.append(("a1", kw)))
    )
    a2 = SimpleNamespace(
        delete=MagicMock(side_effect=lambda **kw: order.append(("a2", kw)))
    )
    user = SimpleNamespace(name="Reviewer")
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[a1, a2])),
        delete=MagicMock(side_effect=lambda **kw: order.append(("review", kw))),
    )

    assert delete_review(review, person=user) is None
    assert order == [
        ("a1", {"skip_log": True}),
        ("a2", {"skip_log": True}),
        ("review", {"log_kwargs": {"person": user, "orga": True}}),
    ]
