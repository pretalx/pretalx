# V2-347 (ReviewSubmissionDelete.action_object_name) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest

from pretalx.orga.views.review import ReviewSubmissionDelete

pytestmark = pytest.mark.unit


def test_V2_347_BB_01_other_users_review_returns_named_review():
    author = SimpleNamespace(pk=1, get_display_name=lambda: "Alice")
    current_user = SimpleNamespace(pk=2, get_display_name=lambda: "Bob")

    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=author)
    view.request = SimpleNamespace(user=current_user)

    assert str(view.action_object_name()) == "Alice's review"


def test_V2_347_BB_02_own_review_returns_your_review():
    same_user = SimpleNamespace(pk=1, get_display_name=lambda: "Alice")

    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=same_user)
    view.request = SimpleNamespace(user=same_user)

    assert str(view.action_object_name()) == "Your review"


def test_V2_347_BB_03_missing_object_returns_your_review():
    view = ReviewSubmissionDelete()
    view.object = None
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))

    assert str(view.action_object_name()) == "Your review"
