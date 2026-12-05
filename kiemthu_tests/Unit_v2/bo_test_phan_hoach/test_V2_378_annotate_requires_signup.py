"""V2-378 (annotate_requires_signup) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `target`, `queryset.query.annotations` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db.models import BooleanField, Case

from pretalx.submission.domain.queries.submission import annotate_requires_signup


def _make_qs(annotations=None):
    annotated_qs = SimpleNamespace(name="annotated_qs")
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations=annotations or {}),
        annotate=MagicMock(return_value=annotated_qs),
    )
    return qs, annotated_qs


def _when_lookups(case_expr):
    return [list(w.condition.children) for w in case_expr.cases]


def test_V2_378_BB_01_already_annotated_returns_unchanged():
    qs, _ = _make_qs(annotations={"_annotated_requires_signup": object()})
    result = annotate_requires_signup(qs, target=None)
    assert result is qs
    qs.annotate.assert_not_called()


def test_V2_378_BB_02_not_annotated_without_target():
    qs, annotated_qs = _make_qs(annotations={})
    result = annotate_requires_signup(qs, target=None)
    assert result is annotated_qs
    qs.annotate.assert_called_once()
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert isinstance(expr, Case)
    assert isinstance(expr.output_field, BooleanField)
    assert expr.default.value is False
    assert _when_lookups(expr) == [
        [("attendee_signup_required", True)],
        [("attendee_signup_required", False)],
        [("track__attendee_signup_required", True)],
        [("submission_type__attendee_signup_required", True)],
    ]


def test_V2_378_BB_03_not_annotated_with_target():
    qs, annotated_qs = _make_qs(annotations={})
    result = annotate_requires_signup(qs, target="submission")
    assert result is annotated_qs
    qs.annotate.assert_called_once()
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert isinstance(expr, Case)
    assert _when_lookups(expr) == [
        [("submission__attendee_signup_required", True)],
        [("submission__attendee_signup_required", False)],
        [("submission__track__attendee_signup_required", True)],
        [("submission__submission_type__attendee_signup_required", True)],
    ]
