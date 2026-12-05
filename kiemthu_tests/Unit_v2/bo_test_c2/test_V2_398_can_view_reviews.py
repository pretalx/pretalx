from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission import rules as rules_mod
from pretalx.submission.rules import can_view_reviews


def _make_submission(phase, has_review=False):
    reviews_qs = SimpleNamespace(exists=MagicMock(return_value=has_review))
    reviews = SimpleNamespace(filter=MagicMock(return_value=reviews_qs))
    return SimpleNamespace(
        event=SimpleNamespace(active_review_phase=phase),
        reviews=reviews,
    )


def test_V2_398_C2_L134_true_can_view_all_reviews(monkeypatch):
    """Phủ nhánh L134->L135 (Đúng): can_view_all_reviews(user, obj) trả về True."""
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: True)
    assert can_view_reviews(SimpleNamespace(pk=1), SimpleNamespace()) is True


def test_V2_398_C2_L134_false_after_review_checks(monkeypatch):
    """Phủ nhánh L134->L136 (Sai): kiểm tra phase và submission.reviews.filter(...).exists()."""
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase_ok = SimpleNamespace(can_see_other_reviews="after_review")
    phase_no = SimpleNamespace(can_see_other_reviews="never")

    assert can_view_reviews(user, _make_submission(None, has_review=True)) is False
    assert can_view_reviews(user, _make_submission(phase_no, has_review=True)) is False
    assert can_view_reviews(user, _make_submission(phase_ok, has_review=False)) is False
    assert can_view_reviews(user, _make_submission(phase_ok, has_review=True)) is True
