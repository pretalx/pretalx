"""V2-264 (QuestionColumnMixin.get_questions) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): user
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.tables import table as table_module
from pretalx.common.tables.table import QuestionColumnMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _DummyTable_bva(QuestionColumnMixin):
    question_target = "submission"

def test_V2_264_BB_05(monkeypatch):
    def fail_qfu(event, user):
        raise AssertionError("Should not call questions_for_user when user.pk == 0")

    monkeypatch.setattr(table_module, "questions_for_user", fail_qfu)
    assert _DummyTable_bva.get_questions(SimpleNamespace(pk=1), SimpleNamespace(pk=0)) == []

def test_V2_264_BB_06(monkeypatch):
    ev = SimpleNamespace(pk=1)
    usr = SimpleNamespace(pk=1)

    monkeypatch.setattr(
        table_module,
        "questions_for_user",
        lambda event, user: SimpleNamespace(filter=lambda target: [f"{target}:{user.pk}"]),
    )
    assert _DummyTable_bva.get_questions(ev, usr) == ["submission:1"]

def test_V2_264_BB_07(monkeypatch):
    ev = SimpleNamespace(pk=1)
    usr = SimpleNamespace(pk=2)

    monkeypatch.setattr(
        table_module,
        "questions_for_user",
        lambda event, user: SimpleNamespace(filter=lambda target: [f"{target}:{user.pk}"]),
    )
    assert _DummyTable_bva.get_questions(ev, usr) == ["submission:2"]
