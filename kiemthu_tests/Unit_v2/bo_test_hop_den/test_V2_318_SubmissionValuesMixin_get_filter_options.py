"""V2-318 (SubmissionValuesMixin.get_filter_options) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user, quyền xem speaker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.tables import submission as submission_tables
from pretalx.orga.tables.submission import SubmissionTable


def _make_user(pk=1, perms=None, tracks=()):
    perms = perms or {}
    return SimpleNamespace(
        pk=pk,
        has_perm=MagicMock(side_effect=lambda perm, obj=None: perms.get(perm, False)),
        get_reviewer_tracks=MagicMock(return_value=list(tracks)),
    )


def test_V2_318_BB_01(monkeypatch):
    event = SimpleNamespace(pk=1)
    track_pk = 101
    user = _make_user(
        pk=1,
        perms={"person.reviewer_list_speakerprofile": True},
        tracks=[track_pk],
    )
    monkeypatch.setattr(submission_tables, "is_only_reviewer", lambda u, ev: True)

    options = SubmissionTable.get_filter_options(event, user)

    assert options["limit_tracks"] == user.get_reviewer_tracks(event)
    assert track_pk in options["limit_tracks"]
    assert options["can_view_speakers"] is True
    for key in SubmissionTable.filter_options:
        assert key in options


def test_V2_318_BB_02(monkeypatch):
    event = SimpleNamespace(pk=1)
    user = _make_user(pk=2, perms={})
    monkeypatch.setattr(submission_tables, "is_only_reviewer", lambda u, ev: False)

    options = SubmissionTable.get_filter_options(event, user)

    assert "limit_tracks" not in options
    assert options["can_view_speakers"] is False


def test_V2_318_BB_03():
    event = SimpleNamespace(pk=1)

    options = SubmissionTable.get_filter_options(event, None)

    assert options["can_view_speakers"] is False
    assert "limit_tracks" not in options


def test_V2_318_BB_04():
    event = SimpleNamespace(pk=1)
    user = _make_user(pk=None)

    options = SubmissionTable.get_filter_options(event, user)

    assert options["can_view_speakers"] is False
    assert "limit_tracks" not in options
    user.has_perm.assert_not_called()
