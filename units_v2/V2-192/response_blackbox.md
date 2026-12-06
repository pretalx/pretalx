# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-192` (`question_answer_summary`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_192_question_answer_summary.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số câu trả lời đã lọc của câu hỏi (question.answers) | Số lượng phần tử (bước nhảy 1) | 3 câu trả lời | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Loại câu hỏi (question.variant), Tập bài nộp lọc (talks), Tập diễn giả lọc (speakers).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Loại câu hỏi (question.variant) | P1: CHOICES hoặc MULTIPLE (nhóm theo lựa chọn); P2: FILE (liệt kê từng tệp với count = 1); P3: Các loại khác như TEXT (nhóm theo nội dung trả lời) | — |
| Số câu trả lời đã lọc của câu hỏi (question.answers) | P1: Có từ 1 câu trả lời trở lên; P2: Rỗng (0 câu trả lời) | — |
| Tập bài nộp lọc (talks) | P1: Danh sách hoặc tập bài nộp truyền vào bộ lọc và count_missing_answers | — |
| Tập diễn giả lọc (speakers) | P1: Danh sách hoặc tập diễn giả truyền vào bộ lọc và count_missing_answers | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-192-BB-01` | Phân hoạch | question.variant: P1 (CHOICES); answers: P1 | answers.count() == 3, count_missing_answers == 1 | question_answer_summary(question=q_choices, talks=talks, speakers=speakers) | Trả về {"answer_count": 3, "missing_answers": 1, "grouped_answers": <nhóm theo options, options__answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-02` | Phân hoạch | question.variant: P1 (MULTIPLE); answers: P1 | answers.count() == 2, count_missing_answers == 0 | question_answer_summary(question=q_multiple, talks=talks, speakers=speakers) | Trả về {"answer_count": 2, "missing_answers": 0, "grouped_answers": <nhóm theo options, options__answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-03` | Phân hoạch | question.variant: P2 (FILE); answers: P1 | answers = [a1, a2], count_missing_answers == 1 | question_answer_summary(question=q_file, talks=talks, speakers=speakers) | Trả về {"answer_count": 2, "missing_answers": 1, "grouped_answers": [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-04` | Phân hoạch | question.variant: P2 (FILE); answers: P2 | answers = [], count_missing_answers == 4 | question_answer_summary(question=q_file, talks=talks, speakers=speakers) | Trả về {"answer_count": 0, "missing_answers": 4, "grouped_answers": []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-05` | Phân hoạch | question.variant: P3 (TEXT); answers: P1 | answers.count() == 5, count_missing_answers == 2 | question_answer_summary(question=q_text, talks=talks, speakers=speakers) | Trả về {"answer_count": 5, "missing_answers": 2, "grouped_answers": <nhóm theo answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-06` | Biên | len(answers) == 0 (min, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 0, grouped_answers == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-07` | Cận biên | len(answers) == 1 (min+1, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [a1] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 1, grouped_answers == [{"answer": a1, "count": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-08` | Cận biên | len(answers) == 2 (vòng lặp > 1 phần tử, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [a1, a2] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 2, grouped_answers == [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_192_question_answer_summary.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_192_question_answer_summary.py
"""V2-192 (question_answer_summary) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): question.answers (sau lọc)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): question.variant, talks, speakers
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
```
