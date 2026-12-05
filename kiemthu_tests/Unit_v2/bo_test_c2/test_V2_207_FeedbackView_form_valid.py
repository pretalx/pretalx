# V2-207 (FeedbackView.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.views.generic import FormView

from pretalx.agenda.views import talk as talk_views
from pretalx.agenda.views.talk import FeedbackView

pytestmark = pytest.mark.unit


def test_feedback_view_form_valid_cannot_give_feedback(monkeypatch):
    """Phủ nhánh L297->L298 (Đúng: not self.can_give_feedback)."""
    invalid_resp = object()
    monkeypatch.setattr(FormView, "form_invalid", lambda self, form: invalid_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(talk_views.messages, "success", msg_mock)

    view = FeedbackView.__new__(FeedbackView)
    view.__dict__["can_give_feedback"] = False
    view.request = SimpleNamespace()
    form = MagicMock()

    assert view.form_valid(form) is invalid_resp
    form.save.assert_not_called()
    msg_mock.assert_not_called()


def test_feedback_view_form_valid_allowed(monkeypatch):
    """Phủ nhánh L297->L299 (Sai: self.can_give_feedback là True)."""
    valid_resp = object()
    monkeypatch.setattr(FormView, "form_valid", lambda self, form: valid_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(talk_views.messages, "success", msg_mock)
    monkeypatch.setattr(
        talk_views,
        "phrases",
        SimpleNamespace(agenda=SimpleNamespace(feedback_success="FEEDBACK_OK")),
    )

    view = FeedbackView.__new__(FeedbackView)
    view.__dict__["can_give_feedback"] = True
    view.request = SimpleNamespace()
    form = MagicMock()

    assert view.form_valid(form) is valid_resp
    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "FEEDBACK_OK")
