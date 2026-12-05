# V2-347 (ReviewSubmissionDelete.action_object_name) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.views.review import ReviewSubmissionDelete

pytestmark = pytest.mark.unit


def test_c2_branch_L757_to_L758_true():
    """Phủ nhánh L757->L758 (Đúng): self.object truthy và self.object.user != self.request.user."""
    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=SimpleNamespace(pk=10, get_display_name=lambda: "Jane"))
    view.request = SimpleNamespace(user=SimpleNamespace(pk=20))

    assert str(view.action_object_name()) == "Jane's review"


def test_c2_branch_L757_to_L759_false_same_user_and_none():
    """Phủ nhánh L757->L759 (Sai): cả khi self.object is None và khi user trùng nhau."""
    user = SimpleNamespace(pk=10, get_display_name=lambda: "Jane")

    view_same = ReviewSubmissionDelete()
    view_same.object = SimpleNamespace(user=user)
    view_same.request = SimpleNamespace(user=user)
    assert str(view_same.action_object_name()) == "Your review"

    view_none = ReviewSubmissionDelete()
    view_none.object = None
    view_none.request = SimpleNamespace(user=user)
    assert str(view_none.action_object_name()) == "Your review"
