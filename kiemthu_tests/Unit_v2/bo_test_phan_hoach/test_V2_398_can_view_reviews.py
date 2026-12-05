"""V2-398 (can_view_reviews) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `can_view_all_reviews(user, obj)`, `obj.event.active_review_phase`, `submission.reviews.filter(user=user).exists()`, `obj` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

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


def test_V2_398_BB_01_can_view_all_reviews_true(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: True)
    user = SimpleNamespace(pk=1)
    obj = SimpleNamespace()
    assert can_view_reviews(user, obj) is True


def test_V2_398_BB_02_no_active_phase(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    obj = _make_submission(phase=None, has_review=True)
    assert can_view_reviews(user, obj) is False


def test_V2_398_BB_03_phase_mode_not_after_review(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase = SimpleNamespace(can_see_other_reviews="never")
    obj = _make_submission(phase=phase, has_review=True)
    assert can_view_reviews(user, obj) is False


def test_V2_398_BB_04_after_review_but_user_not_reviewed(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase = SimpleNamespace(can_see_other_reviews="after_review")
    obj = _make_submission(phase=phase, has_review=False)
    assert can_view_reviews(user, obj) is False
    obj.reviews.filter.assert_called_once_with(user=user)


def test_V2_398_BB_05_after_review_and_user_reviewed(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=1)
    phase = SimpleNamespace(can_see_other_reviews="after_review")
    obj = _make_submission(phase=phase, has_review=True)
    assert can_view_reviews(user, obj) is True
    obj.reviews.filter.assert_called_once_with(user=user)


def test_V2_398_BB_06_wrapper_object_with_submission(monkeypatch):
    monkeypatch.setattr(rules_mod, "can_view_all_reviews", lambda u, o: False)
    user = SimpleNamespace(pk=2)
    phase = SimpleNamespace(can_see_other_reviews="after_review")
    sub = _make_submission(phase=phase, has_review=True)
    wrapper = SimpleNamespace(event=sub.event, submission=sub)
    assert can_view_reviews(user, wrapper) is True
    sub.reviews.filter.assert_called_once_with(user=user)
