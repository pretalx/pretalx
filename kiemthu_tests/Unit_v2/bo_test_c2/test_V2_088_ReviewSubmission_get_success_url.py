# V2-088 (ReviewSubmission.get_success_url) — Bộ test Hộp trắng (C2)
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
        return FakeQuerySet([item for item in self.items if item.pk not in excluded])

    def first(self):
        return self.items[0] if self.items else None


def _make_sub(pk):
    return SimpleNamespace(pk=pk, orga_urls=SimpleNamespace(reviews=f"/orga/sub/{pk}/reviews/"))


def _make_view(action, ignored=None, submission_pk=1):
    session = {} if ignored is None else {"ev_ignored_reviews": ignored}
    request = SimpleNamespace(
        POST={"review_submit": action} if action is not None else {},
        session=session,
        event=SimpleNamespace(slug="ev", orga_urls=SimpleNamespace(reviews="/orga/reviews/")),
        user=SimpleNamespace(pk=7),
    )
    return SimpleNamespace(request=request, submission=_make_sub(submission_pk))


def test_c2_branch_L710_true_save_returns_immediately():
    """Phủ nhánh L710->L711 (Đúng)."""
    view = _make_view("save")
    assert ReviewSubmission.get_success_url(view) == "/orga/sub/1/reviews/"


def test_c2_branch_L710_false_L720_false_L730_true(monkeypatch):
    """Phủ nhánh L710->L714 (Sai), L720->L729 (Sai), L730->L731 (Đúng)."""
    view = _make_view("save_and_next", ignored=[1])
    qs = FakeQuerySet([_make_sub(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == [1]


def test_c2_branch_L720_true_L726_true_L730_true(monkeypatch):
    """Phủ nhánh L720->L725 (Đúng), L726->L727 (Đúng), L730->L731 (Đúng)."""
    view = _make_view("skip_for_now", ignored=[1, 2], submission_pk=1)
    qs = FakeQuerySet([_make_sub(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == [1]
    assert qs.exclude_calls == [[1, 2], [1]]


def test_c2_branch_L720_true_L726_false_L730_false(monkeypatch):
    """Phủ nhánh L720->L725 (Đúng), L726->L728 (Sai), L730->L732 (Sai)."""
    view = _make_view("save_and_next", ignored=[])
    qs = FakeQuerySet([])
    msg_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)
    monkeypatch.setattr(review_module.messages, "success", msg_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []
    assert qs.exclude_calls == [[]]
    msg_mock.assert_called_once()
