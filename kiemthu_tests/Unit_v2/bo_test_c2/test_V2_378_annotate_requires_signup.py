from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import annotate_requires_signup


def test_V2_378_C2_L219_true_already_annotated():
    """Phủ nhánh L219->L220 (Đúng): đã có '_annotated_requires_signup' trong annotations."""
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={"_annotated_requires_signup": True}),
        annotate=MagicMock(),
    )
    assert annotate_requires_signup(qs) is qs
    qs.annotate.assert_not_called()


def test_V2_378_C2_L219_false_no_target(monkeypatch):
    """Phủ nhánh L219->L221 (Sai) với target=None (stub ORM Case/When/Value/BooleanField)."""
    monkeypatch.setattr(sub_queries, "Value", lambda v: ("Value", v))
    monkeypatch.setattr(sub_queries, "BooleanField", lambda: "BooleanField")
    monkeypatch.setattr(sub_queries, "When", lambda then=None, **kw: ("When", kw, then))
    monkeypatch.setattr(
        sub_queries, "Case", lambda *cases, **kw: ("Case", cases, kw)
    )

    annotated = object()
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated),
    )

    result = annotate_requires_signup(qs, target=None)
    assert result is annotated
    qs.annotate.assert_called_once()
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert expr == (
        "Case",
        (
            ("When", {"attendee_signup_required": True}, ("Value", True)),
            ("When", {"attendee_signup_required": False}, ("Value", False)),
            ("When", {"track__attendee_signup_required": True}, ("Value", True)),
            (
                "When",
                {"submission_type__attendee_signup_required": True},
                ("Value", True),
            ),
        ),
        {"default": ("Value", False), "output_field": "BooleanField"},
    )


def test_V2_378_C2_L219_false_with_target(monkeypatch):
    """Phủ nhánh L219->L221 (Sai) với target không rỗng."""
    monkeypatch.setattr(sub_queries, "Value", lambda v: ("Value", v))
    monkeypatch.setattr(sub_queries, "BooleanField", lambda: "BooleanField")
    monkeypatch.setattr(sub_queries, "When", lambda then=None, **kw: ("When", kw, then))
    monkeypatch.setattr(
        sub_queries, "Case", lambda *cases, **kw: ("Case", cases, kw)
    )

    annotated = object()
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated),
    )

    result = annotate_requires_signup(qs, target="submission")
    assert result is annotated
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert expr[1][0] == (
        "When",
        {"submission__attendee_signup_required": True},
        ("Value", True),
    )
    assert expr[1][3] == (
        "When",
        {"submission__submission_type__attendee_signup_required": True},
        ("Value", True),
    )
