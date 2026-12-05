# V2-229 (SubmissionsListView.drafts) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsListView

pytestmark = pytest.mark.unit


def _stub_submission(monkeypatch, items):
    class _QS:
        def with_cfp_page_data(self):
            return items

    monkeypatch.setattr(
        user_views,
        "Submission",
        SimpleNamespace(all_objects=SimpleNamespace(filter=lambda **kw: _QS())),
    )


def test_submissions_list_view_drafts_empty_loop(monkeypatch):
    """Phủ nhánh L257->L259 (thoát vòng lặp ngay khi 0 phần tử)."""
    _stub_submission(monkeypatch, [])
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=object(), user=object())

    assert view.drafts == []


def test_submissions_list_view_drafts_non_empty_loop(monkeypatch):
    """Phủ nhánh L257->L258 (lặp 2 lần) và L257->L259 (thoát vòng lặp)."""
    d1, d2 = SimpleNamespace(event=None), SimpleNamespace(event=None)
    _stub_submission(monkeypatch, [d1, d2])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    res = view.drafts
    assert res == [d1, d2]
    assert d1.event is event and d2.event is event
