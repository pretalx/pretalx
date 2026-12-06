# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-398` (`can_view_reviews`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_398_can_view_reviews.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Can_view_all_reviews(user, obj) | P1: True (được xem tất cả review); P2: False | — |
| Obj.event.active_review_phase | P1: None; P2: can_see_other_reviews == "after_review"; P3: can_see_other_reviews != "after_review" (vd. "never") | — |
| Submission.reviews.filter(user=user).exists() | P1: True (người dùng đã viết review); P2: False (chưa viết review) | — |
| Obj | P1: đối tượng submission trực tiếp; P2: đối tượng bọc có .submission | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-398-BB-01` | Phân hoạch | can_view_all_reviews: P1 | can_view_all_reviews stub trả về True | can_view_reviews(user, obj) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-02` | Phân hoạch | can_view_all_reviews: P2; phase: P1 | can_view_all_reviews trả về False | obj.event.active_review_phase=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-03` | Phân hoạch | can_view_all_reviews: P2; phase: P3; exists: P1 | can_view_all_reviews trả về False | phase.can_see_other_reviews="never", exists=True | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-04` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P2 | can_view_all_reviews trả về False | phase.can_see_other_reviews="after_review", exists=False | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-05` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P1; obj: P1 | can_view_all_reviews trả về False | phase.can_see_other_reviews="after_review", exists=True, obj là submission | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-06` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P1; obj: P2 | can_view_all_reviews trả về False | wrapper có .event và .submission với exists=True | True | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_398_can_view_reviews.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_398_can_view_reviews.py
"""V2-398 (can_view_reviews) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): can_view_all_reviews(user, obj), obj.event.active_review_phase, submission.reviews.filter(user=user).exists(), obj
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission import rules as rules_mod

from pretalx.submission.rules import can_view_reviews

def _make_submission(phase, has_review=False):
    reviews_qs = SimpleNamespace(exists=MagicMock(return_value=has_review))
    reviews = SimpleNamespace(filter=MagicMock(return_value=reviews_qs))
    return SimpleNamespace(
        event=SimpleNamespace(active_review_phase=phase),
        reviews=reviews,
    )

def test_V2_398_BB_01_can_view_all_reviews_true(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: True)
    user = SimpleNamespace(pk=1)
    obj = SimpleNamespace()
    assert can_view_reviews(user, obj) is True

def test_V2_398_BB_02_no_active_phase(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    obj = _make_submission(phase=None, has_review=True)
    assert can_view_reviews(user, obj) is False

def test_V2_398_BB_03_phase_mode_not_after_review(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase = SimpleNamespace(can_see_other_reviews="never")
    obj = _make_submission(phase=phase, has_review=True)
    assert can_view_reviews(user, obj) is False

def test_V2_398_BB_04_after_review_but_user_not_reviewed(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase = SimpleNamespace(can_see_other_reviews="after_review")
    obj = _make_submission(phase=phase, has_review=False)
    assert can_view_reviews(user, obj) is False
    obj.reviews.filter.assert_called_once_with(user=user)

def test_V2_398_BB_05_after_review_and_user_reviewed(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase = SimpleNamespace(can_see_other_reviews="after_review")
    obj = _make_submission(phase=phase, has_review=True)
    assert can_view_reviews(user, obj) is True
    obj.reviews.filter.assert_called_once_with(user=user)

def test_V2_398_BB_06_wrapper_object_with_submission(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=2)
    phase = SimpleNamespace(can_see_other_reviews="after_review")
    sub = _make_submission(phase=phase, has_review=True)
    wrapper = SimpleNamespace(event=sub.event, submission=sub)
    assert can_view_reviews(user, wrapper) is True
    sub.reviews.filter.assert_called_once_with(user=user)
```
