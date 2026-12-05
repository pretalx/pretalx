# V2-264 (QuestionColumnMixin.get_questions) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import table as table_module
from pretalx.common.tables.table import QuestionColumnMixin


pytestmark = pytest.mark.unit


class _DummyTable(QuestionColumnMixin):
    question_target = "submission"


def test_V2_264_c2_guard_true():
    ev = SimpleNamespace(pk=1)
    assert _DummyTable.get_questions(None, SimpleNamespace(pk=1)) == []
    assert _DummyTable.get_questions(ev, None) == []
    assert _DummyTable.get_questions(ev, SimpleNamespace(pk=None)) == []


def test_V2_264_c2_guard_false(monkeypatch):
    ev = SimpleNamespace(pk=2)
    usr = SimpleNamespace(pk=9)
    monkeypatch.setattr(
        table_module,
        "questions_for_user",
        lambda event, user: SimpleNamespace(
            filter=lambda target: (event.pk, user.pk, target)
        ),
    )
    assert _DummyTable.get_questions(ev, usr) == (2, 9, "submission")
