"""V2-181 (ReviewViewMixin.read_only) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `is_speaker` (`submission.speakers.filter(user=...).exists()`), trạng thái `self.object`, `self.request.user.has_perm(...)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views.review import ReviewViewMixin


class DummyReviewView(ReviewViewMixin):
    pass


def _make_view(*, is_speaker, obj, get_obj_val, has_perm_val):
    view = DummyReviewView()
    speakers_qs = MagicMock()
    speakers_qs.exists.return_value = is_speaker
    speakers_mgr = MagicMock()
    speakers_mgr.filter.return_value = speakers_qs
    submission = SimpleNamespace(speakers=speakers_mgr)
    user = SimpleNamespace(has_perm=MagicMock(return_value=has_perm_val))

    view.submission = submission
    view.request = SimpleNamespace(user=user)
    view.object = obj
    view.get_object = MagicMock(return_value=get_obj_val)
    return view, user, submission


def test_V2_181_BB_01_speaker_is_always_read_only():
    view, user, _ = _make_view(is_speaker=True, obj=None, get_obj_val=None, has_perm_val=True)

    assert view.read_only is True
    user.has_perm.assert_not_called()


def test_V2_181_BB_02_existing_review_with_update_perm_is_writable():
    review = SimpleNamespace(_state=SimpleNamespace(adding=False))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=True)

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.update_review", review)


def test_V2_181_BB_03_existing_review_without_update_perm_is_read_only():
    review = SimpleNamespace(_state=SimpleNamespace(adding=False))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=False)

    assert view.read_only is True
    user.has_perm.assert_called_once_with("submission.update_review", review)


def test_V2_181_BB_04_no_review_with_review_perm_uses_submission():
    view, user, submission = _make_view(
        is_speaker=False, obj=None, get_obj_val=None, has_perm_val=True
    )

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.review_submission", submission)


def test_V2_181_BB_05_unsaved_review_without_review_perm_is_read_only():
    review = SimpleNamespace(_state=SimpleNamespace(adding=True))
    view, user, _ = _make_view(
        is_speaker=False, obj=review, get_obj_val=review, has_perm_val=False
    )

    assert view.read_only is True
    user.has_perm.assert_called_once_with("submission.review_submission", review)
