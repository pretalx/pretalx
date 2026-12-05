# V2-353 (SubmissionContent.object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404

from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionContent

pytestmark = pytest.mark.unit


def test_c2_try_succeeds_returns_submission(monkeypatch):
    """Phủ nhánh L544->EXIT (try thành công): trả về đối tượng tìm thấy."""
    sub = SimpleNamespace(pk=9, code="XYZ")
    monkeypatch.setattr(submission_views, "get_object_or_404", lambda qs, **kw: sub)

    view = SubmissionContent()
    view.kwargs = {"code": "XYZ"}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/XYZ/")

    assert view.object is sub


def test_c2_branch_L549_to_L550_http404_new_path_returns_none(monkeypatch):
    """Phủ nhánh L549->L550 (Đúng): except Http404 và path kết thúc '/new' -> return None."""
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=Http404("missing")),
    )

    view = SubmissionContent()
    view.kwargs = {}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new///")

    assert view.object is None


def test_c2_branch_L549_to_L551_http404_other_path_returns_not_found(monkeypatch):
    """Phủ nhánh L549->L551 (Sai): except Http404 và path không kết thúc '/new' -> return not_found."""
    err = Http404("missing")
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=err),
    )

    view = SubmissionContent()
    view.kwargs = {"code": "MISSING"}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new-draft/")

    assert view.object is err
