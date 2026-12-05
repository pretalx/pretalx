"""V2-381 (replace_question_options) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `options_data`, `question` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock, call

import pytest

from pretalx.submission.domain import question as question_mod
from pretalx.submission.domain.question import replace_question_options


def _make_question():
    events = []
    delete_mock = MagicMock(side_effect=lambda: events.append("delete"))
    create_mock = MagicMock(side_effect=lambda **kw: events.append(("create", kw)))
    options = SimpleNamespace(
        all=MagicMock(return_value=SimpleNamespace(delete=delete_mock)),
        create=create_mock,
    )
    return SimpleNamespace(options=options), delete_mock, create_mock, events


def test_V2_381_BB_01_empty_options_deletes_only(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock, _ = _make_question()

    result = replace_question_options(question=question, options_data=[])
    assert result is None
    delete_mock.assert_called_once_with()
    create_mock.assert_not_called()


def test_V2_381_BB_02_multiple_options_replaces_in_order(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock, events = _make_question()
    data = [
        {"answer": "Yes", "position": 0},
        {"answer": "No", "position": 1, "identifier": "no"},
    ]

    result = replace_question_options(question=question, options_data=data)
    assert result is None
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [
        call(answer="Yes", position=0),
        call(answer="No", position=1, identifier="no"),
    ]
    assert events[0] == "delete"


def test_V2_381_BB_03_none_options_data_raises_type_error(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, _, _, _ = _make_question()

    with pytest.raises(TypeError):
        replace_question_options(question=question, options_data=None)
