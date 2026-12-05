"""V2-378 (annotate_requires_signup) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `target` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain.queries.submission import annotate_requires_signup


def _make_qs():
    annotated_qs = SimpleNamespace(name="annotated_qs")
    return SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated_qs),
    )


def _when_lookups(case_expr):
    return [list(w.condition.children) for w in case_expr.cases]


def test_V2_378_BB_04_empty_string_target_boundary():
    qs = _make_qs()
    annotate_requires_signup(qs, target="")
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert _when_lookups(expr) == [
        [("attendee_signup_required", True)],
        [("attendee_signup_required", False)],
        [("track__attendee_signup_required", True)],
        [("submission_type__attendee_signup_required", True)],
    ]


def test_V2_378_BB_05_single_char_target_near_boundary():
    qs = _make_qs()
    annotate_requires_signup(qs, target="s")
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert _when_lookups(expr) == [
        [("s__attendee_signup_required", True)],
        [("s__attendee_signup_required", False)],
        [("s__track__attendee_signup_required", True)],
        [("s__submission_type__attendee_signup_required", True)],
    ]
