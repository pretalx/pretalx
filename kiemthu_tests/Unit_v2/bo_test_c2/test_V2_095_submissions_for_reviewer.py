# V2-095 (submissions_for_reviewer) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.submission.domain.queries import submission as sub_query_module
from pretalx.submission.domain.queries.submission import submissions_for_reviewer

pytestmark = pytest.mark.unit


class ChainQuerySet:
    def __init__(self):
        self.ops = []

    def exclude(self, **kwargs):
        self.ops.append(("exclude", kwargs))
        return self

    def filter(self, **kwargs):
        self.ops.append(("filter", kwargs))
        return self


def test_c2_L332_true_anonymous():
    """Phủ nhánh L332->L333 (Đúng qua is_anonymous=True)."""
    empty = ChainQuerySet()
    event = SimpleNamespace(submissions=SimpleNamespace(none=MagicMock(return_value=empty)))
    user = SimpleNamespace(is_anonymous=True, get_permissions_for_event=MagicMock())

    assert submissions_for_reviewer(ChainQuerySet(), event, user) is empty


def test_c2_L332_true_missing_permission():
    """Phủ nhánh L332->L333 (Đúng qua không có quyền is_reviewer)."""
    empty = ChainQuerySet()
    event = SimpleNamespace(submissions=SimpleNamespace(none=MagicMock(return_value=empty)))
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value=set()),
    )

    assert submissions_for_reviewer(ChainQuerySet(), event, user) is empty


def test_c2_L332_false_L334_true_L338_false_L341_true(monkeypatch):
    """Phủ nhánh L332->L334 (Sai), L334->L335 (Đúng), L338->L340 (Sai), L341->L342 (Đúng)."""
    empty = ChainQuerySet()
    event = SimpleNamespace(
        active_review_phase=None,
        submissions=SimpleNamespace(none=MagicMock(return_value=empty)),
    )
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value={"is_reviewer"}),
        get_reviewer_tracks=MagicMock(return_value=["track_a"]),
    )
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(ChainQuerySet(), event, user)

    assert res is empty
    assert empty.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"track__in": ["track_a"]}),
    ]


def test_c2_L334_false_L338_true(monkeypatch):
    """Phủ nhánh L334->L336 (Sai) và L338->L339 (Đúng)."""
    qs = ChainQuerySet()
    event = SimpleNamespace(
        active_review_phase=SimpleNamespace(proposal_visibility="assigned"),
        submissions=SimpleNamespace(none=MagicMock()),
    )
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value={"is_reviewer"}),
        get_reviewer_tracks=MagicMock(),
    )
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"is_assigned__gte": 1}),
    ]


def test_c2_L334_false_L338_false_L341_false(monkeypatch):
    """Phủ nhánh L334->L336 (Sai), L338->L340 (Sai), L341->L343 (Sai)."""
    qs = ChainQuerySet()
    event = SimpleNamespace(
        active_review_phase=SimpleNamespace(proposal_visibility="all"),
        submissions=SimpleNamespace(none=MagicMock()),
    )
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value={"is_reviewer"}),
        get_reviewer_tracks=MagicMock(return_value=None),
    )
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [("exclude", {"speakers__user": user})]
