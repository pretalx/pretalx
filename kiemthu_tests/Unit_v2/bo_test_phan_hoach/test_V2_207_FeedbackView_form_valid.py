"""V2-207 (FeedbackView.form_valid) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.can_give_feedback`, `form` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-207 (FeedbackView.form_valid) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock
from django.views.generic import FormView

from pretalx.agenda.views import talk as talk_views
from pretalx.agenda.views.talk import FeedbackView


def _make_view(can_give_feedback):
    view = FeedbackView.__new__(FeedbackView)
    view.__dict__["can_give_feedback"] = can_give_feedback
    view.request = SimpleNamespace()
    return view


def test_V2_207_BB_01(monkeypatch):
    valid_resp = object()
    monkeypatch.setattr(FormView, "form_valid", lambda self, form: valid_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(talk_views.messages, "success", msg_mock)
    monkeypatch.setattr(
        talk_views,
        "phrases",
        SimpleNamespace(agenda=SimpleNamespace(feedback_success="FEEDBACK_OK")),
    )

    view = _make_view(True)
    form = MagicMock()

    res = view.form_valid(form)

    assert res is valid_resp
    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "FEEDBACK_OK")


def test_V2_207_BB_02(monkeypatch):
    invalid_resp = object()
    monkeypatch.setattr(FormView, "form_invalid", lambda self, form: invalid_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(talk_views.messages, "success", msg_mock)

    view = _make_view(False)
    form = MagicMock()

    res = view.form_valid(form)

    assert res is invalid_resp
    form.save.assert_not_called()
    msg_mock.assert_not_called()
