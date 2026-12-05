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


def test_V2_181_C2_01_speaker_true_branch():
    """Phủ nhánh L523→L524 (True)."""
    view, user, _ = _make_view(is_speaker=True, obj=None, get_obj_val=None, has_perm_val=True)

    assert view.read_only is True
    user.has_perm.assert_not_called()


def test_V2_181_C2_02_existing_object_true_branch():
    """Phủ nhánh L523→L525 (False), L525→L526 (True)."""
    review = SimpleNamespace(_state=SimpleNamespace(adding=False))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=True)

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.update_review", review)


def test_V2_181_C2_03_object_none_false_branch():
    """Phủ nhánh L523→L525 (False), L525→L529 (False do object=None)."""
    view, user, submission = _make_view(
        is_speaker=False, obj=None, get_obj_val=None, has_perm_val=False
    )

    assert view.read_only is True
    user.has_perm.assert_called_once_with("submission.review_submission", submission)


def test_V2_181_C2_04_object_adding_false_branch():
    """Phủ nhánh L523→L525 (False), L525→L529 (False do _state.adding=True)."""
    review = SimpleNamespace(_state=SimpleNamespace(adding=True))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=True)

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.review_submission", review)
