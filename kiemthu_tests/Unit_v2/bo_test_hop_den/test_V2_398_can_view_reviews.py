"""V2-398 (can_view_reviews) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): can_view_all_reviews(user, obj), obj.event.active_review_phase, submission.reviews.filter(user=user).exists(), obj
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
