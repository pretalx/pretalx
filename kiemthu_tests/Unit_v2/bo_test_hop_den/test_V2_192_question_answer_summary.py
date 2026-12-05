"""V2-192 (question_answer_summary) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): question.answers (sau lọc theo talks, speakers), `question.answers` (sau lọc theo `talks`, `speakers`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): question.variant
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.submission.domain.queries import question as question_mod
from pretalx.submission.domain.queries.question import question_answer_summary
from pretalx.submission.enums import QuestionVariant

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _FakeAnswersQuerySet:
    def __init__(self, items, grouped_result=None):
        self._items = list(items)
        self._grouped_result = grouped_result
        self.calls = []

    def filter(self, *args, **kwargs):
        self.calls.append(("filter", args, kwargs))
        return self

    def order_by(self, *args):
        self.calls.append(("order_by", args))
        if args == ("-count",):
            return self._grouped_result
        return self

    def distinct(self):
        self.calls.append(("distinct",))
        return self

    def values(self, *args):
        self.calls.append(("values", args))
        return self

    def annotate(self, **kwargs):
        self.calls.append(("annotate", tuple(kwargs.keys())))
        return self

    def count(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

def _setup(monkeypatch, variant, items, missing_count, grouped_result=None):
    qs = _FakeAnswersQuerySet(items, grouped_result=grouped_result)
    q = SimpleNamespace(variant=variant, answers=qs)
    missing_mock = MagicMock(return_value=missing_count)
    monkeypatch.setattr(question_mod, "count_missing_answers", missing_mock)
    return q, qs, missing_mock

def test_V2_192_BB_01_choices_variant(monkeypatch):
    grouped = [{"options": 1, "options__answer": "Yes", "count": 3}]
    q, qs, missing = _setup(monkeypatch, QuestionVariant.CHOICES, [1, 2, 3], 1, grouped)
    talks, speakers = ["t1"], ["s1"]

    res = question_answer_summary(question=q, talks=talks, speakers=speakers)

    assert res == {"answer_count": 3, "missing_answers": 1, "grouped_answers": grouped}
    assert ("order_by", ("options",)) in qs.calls
    assert ("values", ("options", "options__answer")) in qs.calls
    missing.assert_called_once_with(q, filter_speakers=speakers, filter_talks=talks)

def test_V2_192_BB_02_multiple_variant(monkeypatch):
    grouped = [{"options": 2, "options__answer": "B", "count": 2}]
    q, qs, _ = _setup(monkeypatch, QuestionVariant.MULTIPLE, [1, 2], 0, grouped)

    res = question_answer_summary(question=q, talks=[], speakers=[])

    assert res == {"answer_count": 2, "missing_answers": 0, "grouped_answers": grouped}
    assert ("values", ("options", "options__answer")) in qs.calls

def test_V2_192_BB_03_file_variant_nonempty(monkeypatch):
    a1, a2 = object(), object()
    q, _, _ = _setup(monkeypatch, QuestionVariant.FILE, [a1, a2], 1)

    res = question_answer_summary(question=q, talks=[], speakers=[])

    assert res == {
        "answer_count": 2,
        "missing_answers": 1,
        "grouped_answers": [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}],
    }

def test_V2_192_BB_04_file_variant_empty(monkeypatch):
    q, _, _ = _setup(monkeypatch, QuestionVariant.FILE, [], 4)

    res = question_answer_summary(question=q, talks=[], speakers=[])

    assert res == {"answer_count": 0, "missing_answers": 4, "grouped_answers": []}

def test_V2_192_BB_05_text_variant_default_branch(monkeypatch):
    grouped = [{"answer": "ok", "count": 5}]
    q, qs, _ = _setup(monkeypatch, QuestionVariant.TEXT, [1, 2, 3, 4, 5], 2, grouped)

    res = question_answer_summary(question=q, talks=[], speakers=[])

    assert res == {"answer_count": 5, "missing_answers": 2, "grouped_answers": grouped}
    assert ("order_by", ("answer",)) in qs.calls
    assert ("values", ("answer",)) in qs.calls

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _FakeFileAnswers:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, *args, **kwargs):
        return self

    def order_by(self, *args):
        return self

    def distinct(self):
        return self

    def count(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

def _run_file(monkeypatch, items):
    monkeypatch.setattr(question_mod, "count_missing_answers", lambda *a, **kw: 0)
    q = SimpleNamespace(variant=QuestionVariant.FILE, answers=_FakeFileAnswers(items))
    return question_answer_summary(question=q, talks=[], speakers=[])

def test_V2_192_BB_06_file_zero_answers(monkeypatch):
    res = _run_file(monkeypatch, [])
    assert res["answer_count"] == 0
    assert res["grouped_answers"] == []

def test_V2_192_BB_07_file_one_answer(monkeypatch):
    a1 = object()
    res = _run_file(monkeypatch, [a1])
    assert res["answer_count"] == 1
    assert res["grouped_answers"] == [{"answer": a1, "count": 1}]

def test_V2_192_BB_08_file_two_answers(monkeypatch):
    a1, a2 = object(), object()
    res = _run_file(monkeypatch, [a1, a2])
    assert res["answer_count"] == 2
    assert res["grouped_answers"] == [
        {"answer": a1, "count": 1},
        {"answer": a2, "count": 1},
    ]
