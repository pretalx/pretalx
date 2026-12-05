# V2-352 (SubmissionSpeakers.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404
from django.views.generic import FormView

from pretalx.orga.views.submission import SubmissionSpeakers

pytestmark = pytest.mark.unit


def test_c2_branch_L476_to_L477_no_perm_raises_http404(monkeypatch):
    """Phủ nhánh L476->L477 (Đúng): not has_perm -> raise Http404."""
    super_mock = MagicMock()
    monkeypatch.setattr(FormView, "post", super_mock)

    view = SubmissionSpeakers()
    view.object = SimpleNamespace(pk=1)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=False)))

    with pytest.raises(Http404):
        view.post(req)

    super_mock.assert_not_called()


def test_c2_branch_L476_to_L478_has_perm_calls_super(monkeypatch):
    """Phủ nhánh L476->L478 (Sai): has_perm True -> super().post(request, *args, **kwargs)."""
    sentinel = object()
    super_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(FormView, "post", super_mock)

    view = SubmissionSpeakers()
    view.object = SimpleNamespace(pk=1)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=True)))

    result = view.post(req, 1, key="val")

    assert result is sentinel
    super_mock.assert_called_once_with(req, 1, key="val")
