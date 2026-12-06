"""V2-382 (delete_review) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách câu trả lời của đánh giá (review.answers.all()): Số lượng phần tử (ε = 1), nom = 3 câu trả lời, biên = 0 (không thể < 0), 1, 2
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Người thực hiện xóa (person): nom = None
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.submission.domain import review as review_mod
from pretalx.submission.domain.review import delete_review

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
