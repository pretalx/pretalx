"""V2-264 (QuestionColumnMixin.get_questions) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `user`, `event` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-264 (QuestionColumnMixin.get_questions) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.tables import table as table_module
from pretalx.common.tables.table import QuestionColumnMixin


pytestmark = pytest.mark.unit


class _DummyTable(QuestionColumnMixin):
    question_target = "speaker"


def test_V2_264_BB_01():
    assert _DummyTable.get_questions(None, SimpleNamespace(pk=5)) == []


def test_V2_264_BB_02():
    assert _DummyTable.get_questions(SimpleNamespace(pk=1), None) == []


def test_V2_264_BB_03():
    assert _DummyTable.get_questions(SimpleNamespace(pk=1), SimpleNamespace(pk=None)) == []


def test_V2_264_BB_04(monkeypatch):
    ev = SimpleNamespace(pk=1)
    usr = SimpleNamespace(pk=5)
    expected = ["q1", "q2"]
    recorded = {}

    class _FakeQS:
        def filter(self, **kwargs):
            recorded["filter"] = kwargs
            return expected

    def fake_qfu(event, user):
        recorded["args"] = (event, user)
        return _FakeQS()

    monkeypatch.setattr(table_module, "questions_for_user", fake_qfu)
    assert _DummyTable.get_questions(ev, usr) == expected
    assert recorded["args"] == (ev, usr)
    assert recorded["filter"] == {"target": "speaker"}
