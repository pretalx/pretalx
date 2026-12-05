"""V2-381 (replace_question_options) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `options_data` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock, call

from pretalx.submission.domain import question as question_mod
from pretalx.submission.domain.question import replace_question_options


def _make_question():
    delete_mock = MagicMock()
    create_mock = MagicMock()
    options = SimpleNamespace(
        all=MagicMock(return_value=SimpleNamespace(delete=delete_mock)),
        create=create_mock,
    )
    return SimpleNamespace(options=options), delete_mock, create_mock


def test_V2_381_BB_04_zero_options_boundary(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock = _make_question()

    replace_question_options(question=question, options_data=[])
    delete_mock.assert_called_once_with()
    assert create_mock.call_count == 0


def test_V2_381_BB_05_one_option_near_boundary(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock = _make_question()

    replace_question_options(question=question, options_data=[{"answer": "A"}])
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [call(answer="A")]


def test_V2_381_BB_06_two_options_near_boundary(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock = _make_question()

    replace_question_options(
        question=question, options_data=[{"answer": "A"}, {"answer": "B"}]
    )
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [call(answer="A"), call(answer="B")]
