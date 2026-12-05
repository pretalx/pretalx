"""V2-099 (has_reviewer_access) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user, obj, event.active_review_phase, user.get_permissions_for_event(event), user.get_reviewer_tracks(event), obj.assigned_reviewers.all()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import ObjectDoesNotExist

from pretalx.submission.rules import has_reviewer_access

pytestmark = pytest.mark.unit

def _make_user(*, is_anonymous=False, perms=None, tracks=None):
    return SimpleNamespace(
        is_anonymous=is_anonymous,
        get_permissions_for_event=MagicMock(return_value=set() if perms is None else set(perms)),
        get_reviewer_tracks=MagicMock(return_value=tracks),
    )

def _make_submission(*, visibility="all", track_id=3, assigned=()):
    phase = None if visibility is None else SimpleNamespace(proposal_visibility=visibility)
    event = SimpleNamespace(active_review_phase=phase)
    return SimpleNamespace(
        event=event,
        track_id=track_id,
        assigned_reviewers=SimpleNamespace(all=lambda: list(assigned)),
    )

def test_V2_099_BB_01_none_or_anonymous_user_returns_false():
    sub = _make_submission()
    assert has_reviewer_access(None, sub) is False
    assert has_reviewer_access(_make_user(is_anonymous=True, perms={"is_reviewer"}), sub) is False

def test_V2_099_BB_02_missing_or_raising_event_returns_false():
    user = _make_user(perms={"is_reviewer"})

    class RaisingObj:
        @property
        def event(self):
            raise ObjectDoesNotExist()

    assert has_reviewer_access(user, RaisingObj()) is False
    assert has_reviewer_access(user, SimpleNamespace(event=None)) is False

def test_V2_099_BB_03_no_active_review_phase_returns_false():
    user = _make_user(perms={"is_reviewer"})
    sub = _make_submission(visibility=None)
    assert has_reviewer_access(user, sub) is False

def test_V2_099_BB_04_without_reviewer_permission_returns_false():
    user = _make_user(perms={"is_orga"})
    sub = _make_submission(visibility="all")
    assert has_reviewer_access(user, sub) is False

def test_V2_099_BB_05_wrapper_object_all_visibility_unrestricted_tracks_returns_true():
    user = _make_user(perms={"is_reviewer"}, tracks=None)
    sub = _make_submission(visibility="all")
    wrapper = SimpleNamespace(submission=sub)
    assert has_reviewer_access(user, wrapper) is True

def test_V2_099_BB_06_all_visibility_track_membership():
    sub = _make_submission(visibility="all", track_id=3)
    user_in = _make_user(perms={"is_reviewer"}, tracks=[3, 4])
    user_out = _make_user(perms={"is_reviewer"}, tracks=[1, 2])
    assert has_reviewer_access(user_in, sub) is True
    assert has_reviewer_access(user_out, sub) is False

def test_V2_099_BB_07_assigned_visibility_checks_assigned_reviewers():
    user = _make_user(perms={"is_reviewer"})
    sub_assigned = _make_submission(visibility="assigned", assigned=[user])
    sub_unassigned = _make_submission(visibility="assigned", assigned=[])
    assert has_reviewer_access(user, sub_assigned) is True
    assert has_reviewer_access(user, sub_unassigned) is False
