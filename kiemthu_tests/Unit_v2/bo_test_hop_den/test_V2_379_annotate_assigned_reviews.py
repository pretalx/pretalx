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
