# Biến đầu vào được kiểm thử: `question.answers` (sau lọc theo `talks`, `speakers`)
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-192 · question_answer_summary — Bộ test Giá trị biên & Cận biên."""

from types import SimpleNamespace

from pretalx.submission.domain.queries import question as question_mod
from pretalx.submission.domain.queries.question import question_answer_summary
from pretalx.submission.enums import QuestionVariant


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
