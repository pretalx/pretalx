"""V2-218 (AnswerOptionViewSet.perform_destroy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
