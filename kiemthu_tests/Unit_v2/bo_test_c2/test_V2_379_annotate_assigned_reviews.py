from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import annotate_assigned_reviews


def test_V2_379_C2_L325_true_already_annotated():
    """Phủ nhánh L325->L326 (Đúng): 'is_assigned' đã tồn tại trong queryset.query.annotations."""
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={"is_assigned": True}),
        annotate=MagicMock(),
    )
    event = SimpleNamespace(id=1)
    user = SimpleNamespace(assigned_reviews=SimpleNamespace(filter=MagicMock()))

    assert annotate_assigned_reviews(qs, event, user) is qs
    user.assigned_reviews.filter.assert_not_called()
    qs.annotate.assert_not_called()


def test_V2_379_C2_L325_false_annotates_exists_subquery(monkeypatch):
    """Phủ nhánh L325->L327 (Sai): stub OuterRef/Subquery/Exists và kiểm tra lời gọi annotate."""
    monkeypatch.setattr(sub_queries, "OuterRef", lambda name: ("OuterRef", name))
    monkeypatch.setattr(sub_queries, "Subquery", lambda qs_obj: ("Subquery", qs_obj))
    monkeypatch.setattr(sub_queries, "Exists", lambda sq: ("Exists", sq))

    assigned_qs = object()
    annotated_qs = object()
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated_qs),
    )
    event = SimpleNamespace(id=1)
    user = SimpleNamespace(
        assigned_reviews=SimpleNamespace(filter=MagicMock(return_value=assigned_qs))
    )

    result = annotate_assigned_reviews(qs, event, user)
    assert result is annotated_qs
    user.assigned_reviews.filter.assert_called_once_with(
        event=event, pk=("OuterRef", "pk")
    )
    qs.annotate.assert_called_once_with(
        is_assigned=("Exists", ("Subquery", assigned_qs))
    )
