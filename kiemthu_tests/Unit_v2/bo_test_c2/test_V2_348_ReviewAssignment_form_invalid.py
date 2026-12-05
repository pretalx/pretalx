# V2-348 (ReviewAssignment.form_invalid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.views.generic import FormView

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit


def test_c2_branch_L925_to_L926_htmx_true(monkeypatch):
    """Phủ nhánh L925->L926 (Đúng): is_htmx(self.request) == True -> render partial."""
    sentinel = object()
    render_mock = MagicMock(return_value=sentinel)
    super_mock = MagicMock()
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(review_views, "render", render_mock)
    monkeypatch.setattr(FormView, "form_invalid", super_mock)

    field_obj = object()
    view = ReviewAssignment()
    view.form_type = "submission"
    view.request = SimpleNamespace(POST={"_field": "sub_1"})

    result = view.form_invalid({"sub_1": field_obj})

    assert result is sentinel
    render_mock.assert_called_once_with(
        view.request,
        "orga/review/assignment.html#assignment-field",
        {"form_field": field_obj, "field_code": "sub_1", "direction": "submission"},
    )
    super_mock.assert_not_called()


def test_c2_branch_L925_to_L936_htmx_false(monkeypatch):
    """Phủ nhánh L925->L936 (Sai): is_htmx(self.request) == False -> super().form_invalid(form)."""
    sentinel = object()
    super_mock = MagicMock(return_value=sentinel)
    render_mock = MagicMock()
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(review_views, "render", render_mock)
    monkeypatch.setattr(FormView, "form_invalid", super_mock)

    view = ReviewAssignment()
    view.form_type = "reviewer"
    view.request = SimpleNamespace(POST={})
    form = MagicMock()

    result = view.form_invalid(form)

    assert result is sentinel
    super_mock.assert_called_once_with(form)
    render_mock.assert_not_called()
