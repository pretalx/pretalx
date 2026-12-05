"""V2-382 (delete_review) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `review.answers.all()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import review as review_mod
from pretalx.submission.domain.review import delete_review


def test_V2_382_BB_03_zero_answers_boundary(monkeypatch):
    monkeypatch.setattr(review_mod.transaction, "atomic", nullcontext)
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[])),
        delete=MagicMock(),
    )
    delete_review(review)
    review.delete.assert_called_once_with(log_kwargs={"person": None, "orga": True})


def test_V2_382_BB_04_one_answer_near_boundary(monkeypatch):
    monkeypatch.setattr(review_mod.transaction, "atomic", nullcontext)
    a1 = SimpleNamespace(delete=MagicMock())
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[a1])),
        delete=MagicMock(),
    )
    delete_review(review)
    a1.delete.assert_called_once_with(skip_log=True)
    review.delete.assert_called_once_with(log_kwargs={"person": None, "orga": True})


def test_V2_382_BB_05_two_answers_near_boundary(monkeypatch):
    monkeypatch.setattr(review_mod.transaction, "atomic", nullcontext)
    a1 = SimpleNamespace(delete=MagicMock())
    a2 = SimpleNamespace(delete=MagicMock())
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[a1, a2])),
        delete=MagicMock(),
    )
    delete_review(review)
    a1.delete.assert_called_once_with(skip_log=True)
    a2.delete.assert_called_once_with(skip_log=True)
    review.delete.assert_called_once_with(log_kwargs={"person": None, "orga": True})
