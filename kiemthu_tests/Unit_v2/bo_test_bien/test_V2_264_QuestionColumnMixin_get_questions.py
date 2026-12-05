"""V2-264 (QuestionColumnMixin.get_questions) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `user` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-264 (QuestionColumnMixin.get_questions) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.tables import table as table_module
from pretalx.common.tables.table import QuestionColumnMixin


pytestmark = pytest.mark.unit


class _DummyTable(QuestionColumnMixin):
    question_target = "submission"


def test_V2_264_BB_05(monkeypatch):
    def fail_qfu(event, user):
        raise AssertionError("Should not call questions_for_user when user.pk == 0")

    monkeypatch.setattr(table_module, "questions_for_user", fail_qfu)
    assert _DummyTable.get_questions(SimpleNamespace(pk=1), SimpleNamespace(pk=0)) == []


def test_V2_264_BB_06(monkeypatch):
    ev = SimpleNamespace(pk=1)
    usr = SimpleNamespace(pk=1)

    monkeypatch.setattr(
        table_module,
        "questions_for_user",
        lambda event, user: SimpleNamespace(filter=lambda target: [f"{target}:{user.pk}"]),
    )
    assert _DummyTable.get_questions(ev, usr) == ["submission:1"]
