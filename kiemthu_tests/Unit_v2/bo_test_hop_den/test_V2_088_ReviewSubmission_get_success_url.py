"""V2-088 (ReviewSubmission.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.POST.get("review_submit"), self.request.session.get(key), unreviewed_submissions_for_user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import review as review_module

from pretalx.orga.views.review import ReviewSubmission

pytestmark = pytest.mark.unit

class FakeQuerySet:
    def __init__(self, items):
        self.items = list(items)
        self.exclude_calls = []

    def exclude(self, pk__in):
        excluded = set(pk__in)
        self.exclude_calls.append(list(pk__in))
        filtered = [item for item in self.items if item.pk not in excluded]
        return FakeQuerySet(filtered)

    def first(self):
        return self.items[0] if self.items else None

def _make_submission(pk):
    return SimpleNamespace(pk=pk, orga_urls=SimpleNamespace(reviews=f"/orga/sub/{pk}/reviews/"))

def _make_view(post_data, session=None, submission_pk=1):
    event = SimpleNamespace(slug="ev", orga_urls=SimpleNamespace(reviews="/orga/reviews/"))
    request = SimpleNamespace(
        POST=post_data,
        session={} if session is None else session,
        event=event,
        user=SimpleNamespace(pk=99),
    )
    return SimpleNamespace(request=request, submission=_make_submission(submission_pk))

def test_V2_088_BB_01_save_returns_current_submission_reviews(monkeypatch):
    view = _make_view({"review_submit": "save"}, session={})
    unreviewed_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", unreviewed_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/1/reviews/"
    assert view.request.session == {}
    unreviewed_mock.assert_not_called()

def test_V2_088_BB_02_save_and_next_finds_next_unreviewed(monkeypatch):
    view = _make_view({"review_submit": "save_and_next"}, session={})
    qs = FakeQuerySet([_make_submission(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []

def test_V2_088_BB_03_skip_for_now_resets_ignore_keeping_current(monkeypatch):
    view = _make_view(
        {"review_submit": "skip_for_now"},
        session={"ev_ignored_reviews": [1, 2]},
        submission_pk=1,
    )
    qs = FakeQuerySet([_make_submission(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == [1]
    assert qs.exclude_calls == [[1, 2], [1]]

def test_V2_088_BB_04_missing_action_resets_ignore_to_empty(monkeypatch):
    view = _make_view({}, session={"ev_ignored_reviews": [2]}, submission_pk=1)
    qs = FakeQuerySet([_make_submission(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []
    assert qs.exclude_calls == [[2], []]

def test_V2_088_BB_05_skip_for_now_same_ignore_set_no_retry_shows_message(monkeypatch):
    view = _make_view(
        {"review_submit": "skip_for_now"},
        session={"ev_ignored_reviews": [1]},
        submission_pk=1,
    )
    qs = FakeQuerySet([_make_submission(1)])
    msg_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)
    monkeypatch.setattr(review_module.messages, "success", msg_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/reviews/"
    assert view.request.session["ev_ignored_reviews"] == [1]
    assert qs.exclude_calls == [[1]]
    msg_mock.assert_called_once()

def test_V2_088_BB_06_no_unreviewed_submissions_left(monkeypatch):
    view = _make_view({"review_submit": "save_and_next"}, session={"ev_ignored_reviews": []})
    qs = FakeQuerySet([])
    msg_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)
    monkeypatch.setattr(review_module.messages, "success", msg_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []
    assert qs.exclude_calls == [[]]
    msg_mock.assert_called_once()
