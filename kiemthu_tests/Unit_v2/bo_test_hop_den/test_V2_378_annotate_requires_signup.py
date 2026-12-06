"""V2-378 (annotate_requires_signup) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Tiền tố trường quan hệ (target): Độ dài chuỗi (ε = 1 ký tự), nom = "submission" (10 ký tự), biên = 0 (không thể < 0), 1
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Chú thích có sẵn của tập truy vấn (queryset.query.annotations): nom = {}
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from django.db.models import BooleanField, Case
from pretalx.submission.domain.queries.submission import annotate_requires_signup

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_qs_bva():
    annotated_qs = SimpleNamespace(name="annotated_qs")
    return SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated_qs),
    )

def test_V2_378_BB_04_empty_string_target_boundary():
    qs = _make_qs_bva()
    annotate_requires_signup(qs, target="")
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert _when_lookups(expr) == [
        [("attendee_signup_required", True)],
        [("attendee_signup_required", False)],
        [("track__attendee_signup_required", True)],
        [("submission_type__attendee_signup_required", True)],
    ]

def test_V2_378_BB_05_single_char_target_near_boundary():
    qs = _make_qs_bva()
    annotate_requires_signup(qs, target="s")
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert _when_lookups(expr) == [
        [("s__attendee_signup_required", True)],
        [("s__attendee_signup_required", False)],
        [("s__track__attendee_signup_required", True)],
        [("s__submission_type__attendee_signup_required", True)],
    ]
