"""V2-218 (AnswerOptionViewSet.perform_destroy) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `instance` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-218 (AnswerOptionViewSet.perform_destroy) — Bộ test Phân hoạch
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import question as question_module
from pretalx.api.views.mixins import PretalxViewSetMixin
from pretalx.api.views.question import AnswerOptionViewSet

pytestmark = pytest.mark.unit


def _make_option(has_answers):
    answers = SimpleNamespace(exists=MagicMock(return_value=has_answers))
    logs = MagicMock()
    return SimpleNamespace(
        answers=answers,
        logged_actions=MagicMock(return_value=logs),
    ), logs


def test_V2_218_BB_01(monkeypatch):
    atomic_mock = MagicMock(side_effect=lambda: nullcontext())
    sentinel = object()
    super_destroy = MagicMock(return_value=sentinel)
    monkeypatch.setattr(question_module.transaction, "atomic", atomic_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = AnswerOptionViewSet.__new__(AnswerOptionViewSet)
    option_obj, logs = _make_option(has_answers=False)

    result = view.perform_destroy(option_obj)

    assert result is sentinel
    atomic_mock.assert_called_once()
    option_obj.logged_actions.assert_called_once()
    logs.delete.assert_called_once()
    super_destroy.assert_called_once_with(option_obj)


def test_V2_218_BB_02(monkeypatch):
    atomic_mock = MagicMock(side_effect=lambda: nullcontext())
    super_destroy = MagicMock()
    monkeypatch.setattr(question_module.transaction, "atomic", atomic_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = AnswerOptionViewSet.__new__(AnswerOptionViewSet)
    option_obj, logs = _make_option(has_answers=True)

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an option object that has been used in answers.",
    ):
        view.perform_destroy(option_obj)

    atomic_mock.assert_not_called()
    logs.delete.assert_not_called()
    super_destroy.assert_not_called()
