from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock, call

from pretalx.submission.domain import question as question_mod
from pretalx.submission.domain.question import replace_question_options


def _patch_atomic(monkeypatch):
    entered = []

    @contextmanager
    def fake_atomic():
        entered.append("enter")
        yield
        entered.append("exit")

    monkeypatch.setattr(question_mod.transaction, "atomic", fake_atomic)
    return entered


def _make_question():
    delete_mock = MagicMock()
    create_mock = MagicMock()
    options = SimpleNamespace(
        all=MagicMock(return_value=SimpleNamespace(delete=delete_mock)),
        create=create_mock,
    )
    return SimpleNamespace(options=options), delete_mock, create_mock


def test_V2_381_C2_L38_loop_zero_times(monkeypatch):
    """Phủ nhánh L38->thoát hàm: vòng lặp 0 lần."""
    entered = _patch_atomic(monkeypatch)
    question, delete_mock, create_mock = _make_question()

    assert replace_question_options(question=question, options_data=[]) is None
    assert entered == ["enter", "exit"]
    delete_mock.assert_called_once_with()
    create_mock.assert_not_called()


def test_V2_381_C2_L38_loop_multiple_times(monkeypatch):
    """Phủ nhánh L38->L39 (lặp) và L38->thoát hàm: vòng lặp 2 lần."""
    entered = _patch_atomic(monkeypatch)
    question, delete_mock, create_mock = _make_question()

    assert (
        replace_question_options(
            question=question,
            options_data=[{"answer": "Opt1"}, {"answer": "Opt2", "position": 1}],
        )
        is None
    )
    assert entered == ["enter", "exit"]
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [
        call(answer="Opt1"),
        call(answer="Opt2", position=1),
    ]
