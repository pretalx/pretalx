"""V2-095 (submissions_for_reviewer) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.is_anonymous, user.get_permissions_for_event(event), event.active_review_phase, user.get_reviewer_tracks(event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.submission.domain.queries import submission as sub_query_module

from pretalx.submission.domain.queries.submission import submissions_for_reviewer

pytestmark = pytest.mark.unit

class ChainQuerySet:
    def __init__(self, name="qs"):
        self.name = name
        self.ops = []

    def exclude(self, **kwargs):
        self.ops.append(("exclude", kwargs))
        return self

    def filter(self, **kwargs):
        self.ops.append(("filter", kwargs))
        return self

def _make_event(phase=None):
    empty_qs = ChainQuerySet("empty")
    return (
        SimpleNamespace(
            active_review_phase=phase,
            submissions=SimpleNamespace(none=MagicMock(return_value=empty_qs)),
        ),
        empty_qs,
    )

def _make_user(*, is_anonymous=False, perms=None, tracks=None):
    return SimpleNamespace(
        is_anonymous=is_anonymous,
        get_permissions_for_event=MagicMock(return_value=set() if perms is None else set(perms)),
        get_reviewer_tracks=MagicMock(return_value=tracks),
    )

def test_V2_095_BB_01_anonymous_user_returns_none():
    qs = ChainQuerySet("input")
    event, empty_qs = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    user = _make_user(is_anonymous=True, perms={"is_reviewer"})

    res = submissions_for_reviewer(qs, event, user)

    assert res is empty_qs
    assert qs.ops == []

def test_V2_095_BB_02_user_without_reviewer_permission_returns_none():
    qs = ChainQuerySet("input")
    event, empty_qs = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    user = _make_user(is_anonymous=False, perms={"is_orga"})

    res = submissions_for_reviewer(qs, event, user)

    assert res is empty_qs
    assert qs.ops == []

def test_V2_095_BB_03_no_active_review_phase_uses_empty_queryset(monkeypatch):
    qs = ChainQuerySet("input")
    event, empty_qs = _make_event(phase=None)
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=None)
    annotate_mock = MagicMock(side_effect=lambda q, e, u: q)
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", annotate_mock)

    res = submissions_for_reviewer(qs, event, user)

    assert res is empty_qs
    assert empty_qs.ops == [("exclude", {"speakers__user": user})]
    annotate_mock.assert_called_once_with(empty_qs, event, user)

def test_V2_095_BB_04_assigned_visibility_filters_is_assigned(monkeypatch):
    qs = ChainQuerySet("input")
    event, _ = _make_event(phase=SimpleNamespace(proposal_visibility="assigned"))
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=["t1"])
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"is_assigned__gte": 1}),
    ]
    user.get_reviewer_tracks.assert_not_called()

def test_V2_095_BB_05_all_visibility_with_reviewer_tracks_filters_track(monkeypatch):
    qs = ChainQuerySet("input")
    event, _ = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    tracks = [SimpleNamespace(pk=1)]
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=tracks)
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"track__in": tracks}),
    ]

def test_V2_095_BB_06_all_visibility_with_none_tracks_returns_unfiltered_tracks(monkeypatch):
    qs = ChainQuerySet("input")
    event, _ = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=None)
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [("exclude", {"speakers__user": user})]
