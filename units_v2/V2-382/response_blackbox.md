# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-382` (`delete_review`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_382_delete_review.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách câu trả lời của đánh giá (`review.answers.all()`) | Số lượng phần tử (bước nhảy 1) | 3 câu trả lời | 0 câu trả lời (không thể < 0), 1 câu trả lời, 2 câu trả lời |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người thực hiện xóa (`person` = `None`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách câu trả lời của đánh giá (`review.answers.all()`) | P1: rỗng `[]`; P2: có ≥ 1 câu trả lời (`Answer`) | — |
| Người thực hiện xóa (`person`) | P1: `None` (mặc định); P2: đối tượng người dùng cụ thể | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-382-BB-01` | Phân hoạch | answers: P1; person: P1 | transaction.atomic được stub; review.answers.all() trả [] | delete_review(review) | Không xóa câu trả lời nào; gọi review.delete(log_kwargs={"person": None, "orga": True}); trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-02` | Phân hoạch | answers: P2; person: P2 | transaction.atomic được stub; review.answers.all() trả [a1, a2] | delete_review(review, person=user) | Gọi a1.delete(skip_log=True), a2.delete(skip_log=True) rồi gọi review.delete(log_kwargs={"person": user, "orga": True}); trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-03` | Biên | số câu trả lời = 0 (không thể < 0) | transaction.atomic được stub | answers=[] | 0 lần gọi answer.delete, 1 lần gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-04` | Cận biên | số câu trả lời = 1 | transaction.atomic được stub | answers=[a1] | 1 lần gọi a1.delete(skip_log=True), sau đó gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-05` | Cận biên | số câu trả lời = 2 | transaction.atomic được stub | answers=[a1, a2] | 2 lần gọi delete(skip_log=True) cho a1, a2, sau đó gọi review.delete | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_382_delete_review.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_382_delete_review.py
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
```
