# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-379` (`annotate_assigned_reviews`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_379_annotate_assigned_reviews.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách.query.annotations | P1: đã chứa khóa "is_assigned"; P2: chưa chứa khóa "is_assigned" | — |
| Event | P1: đối tượng sự kiện hợp lệ | — |
| User | P1: người dùng có assigned_reviews.filter(...) hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-379-BB-01` | Phân hoạch | annotations: P1; event: P1; user: P1 | queryset.query.annotations = {"is_assigned": ...} | annotate_assigned_reviews(queryset, event, user) | Trả về nguyên queryset, không gọi user.assigned_reviews.filter và queryset.annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-379-BB-02` | Phân hoạch | annotations: P2; event: P1; user: P1 | queryset.query.annotations = {} | annotate_assigned_reviews(queryset, event, user) | Gọi user.assigned_reviews.filter(event=event, pk=OuterRef("pk")), gọi queryset.annotate(is_assigned=Exists(Subquery(assigned))) và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_379_annotate_assigned_reviews.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_379_annotate_assigned_reviews.py
"""V2-379 (annotate_assigned_reviews) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): queryset.query.annotations, event, user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from django.db.models import OuterRef

from pretalx.submission.domain.queries import submission as sub_queries

from pretalx.submission.domain.queries.submission import annotate_assigned_reviews

def test_V2_379_BB_01_already_annotated_returns_unchanged():
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={"is_assigned": object()}),
        annotate=MagicMock(),
    )
    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(assigned_reviews=SimpleNamespace(filter=MagicMock()))

    result = annotate_assigned_reviews(qs, event, user)
    assert result is qs
    user.assigned_reviews.filter.assert_not_called()
    qs.annotate.assert_not_called()

def test_V2_379_BB_02_not_annotated_adds_is_assigned(monkeypatch):
    annotated_qs = SimpleNamespace(name="annotated")
    filtered_qs = SimpleNamespace(name="filtered_assigned")
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated_qs),
    )
    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(
        assigned_reviews=SimpleNamespace(filter=MagicMock(return_value=filtered_qs))
    )

    monkeypatch.setattr(sub_queries, "Subquery", lambda q: ("Subquery", q))
    monkeypatch.setattr(sub_queries, "Exists", lambda sq: ("Exists", sq))

    result = annotate_assigned_reviews(qs, event, user)
    assert result is annotated_qs
    user.assigned_reviews.filter.assert_called_once_with(
        event=event, pk=OuterRef("pk")
    )
    qs.annotate.assert_called_once_with(
        is_assigned=("Exists", ("Subquery", filtered_qs))
    )
```
