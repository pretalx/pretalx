# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-192` (`question_answer_summary`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 211–241)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_192_question_answer_summary.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-192-WB-01 | `START → 1 → 3 → 5 → 6 → EXIT` | L219→L226 (không khớp); L226→L228 (không khớp) |
| P2 | V2-192-WB-02 | `START → 1 → 2 → 6 → EXIT` | L219→L220 (khớp) |
| P3 | V2-192-WB-03 | `START → 1 → 3 → 4 → 6 → EXIT` | L219→L226 (không khớp); L226→L227 (khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-192-WB-01 | P1 | `test_V2_192_C2_03_other_variant_matches_wildcard_case` | q = SimpleNamespace(variant=QuestionVariant.NUMBER, answers=_FakeQS([1, 2], grouped=['num…; res = question_answer_summary(question=q, talks=[], speakers=[]) | assert res == {'answer_count': 2, 'missing_answers': 3, 'grouped_answers': ['num']} | L219→L226 (không khớp); L226→L228 (không khớp) | Pass |
| V2-192-WB-02 | P2 | `test_V2_192_C2_01_choices_and_multiple_match_first_case` | Gọi `test_V2_192_C2_01_choices_and_multiple_match_first_case` | assert res['grouped_answers'] == ['g'] | L219→L220 (khớp) | Pass |
| V2-192-WB-03 | P3 | `test_V2_192_C2_02_file_matches_second_case_loop_0_1_2` | Gọi `test_V2_192_C2_02_file_matches_second_case_loop_0_1_2` | assert res['grouped_answers'] == [{'answer': x, 'count': 1} for x in items] | L219→L226 (không khớp); L226→L227 (khớp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_192_question_answer_summary.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_192_question_answer_summary.py
"""V2-192 · question_answer_summary — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace

from pretalx.submission.domain.queries import question as question_mod
from pretalx.submission.domain.queries.question import question_answer_summary
from pretalx.submission.enums import QuestionVariant


class _FakeQS:
    def __init__(self, items, grouped=None):
        self._items = list(items)
        self._grouped = grouped

    def filter(self, *args, **kwargs):
        return self

    def order_by(self, *args):
        if args == ("-count",):
            return self._grouped
        return self

    def distinct(self):
        return self

    def values(self, *args):
        return self

    def annotate(self, **kwargs):
        return self

    def count(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)


def test_V2_192_C2_01_choices_and_multiple_match_first_case(monkeypatch):
    # Phủ L219->L220 (khớp CHOICES | MULTIPLE)
    monkeypatch.setattr(question_mod, "count_missing_answers", lambda *a, **kw: 0)
    for variant in (QuestionVariant.CHOICES, QuestionVariant.MULTIPLE):
        q = SimpleNamespace(variant=variant, answers=_FakeQS([1], grouped=["g"]))
        res = question_answer_summary(question=q, talks=[], speakers=[])
        assert res["grouped_answers"] == ["g"]


def test_V2_192_C2_02_file_matches_second_case_loop_0_1_2(monkeypatch):
    # Phủ L219->L226 (không khớp), L226->L227 (khớp FILE), vòng lặp 0/1/2 lần
    monkeypatch.setattr(question_mod, "count_missing_answers", lambda *a, **kw: 0)
    for items in ([], ["f1"], ["f1", "f2"]):
        q = SimpleNamespace(variant=QuestionVariant.FILE, answers=_FakeQS(items))
        res = question_answer_summary(question=q, talks=[], speakers=[])
        assert res["grouped_answers"] == [{"answer": x, "count": 1} for x in items]


def test_V2_192_C2_03_other_variant_matches_wildcard_case(monkeypatch):
    # Phủ L219->L226 (không khớp) và L226->L228 (không khớp -> case _)
    monkeypatch.setattr(question_mod, "count_missing_answers", lambda *a, **kw: 3)
    q = SimpleNamespace(
        variant=QuestionVariant.NUMBER, answers=_FakeQS([1, 2], grouped=["num"])
    )
    res = question_answer_summary(question=q, talks=[], speakers=[])
    assert res == {"answer_count": 2, "missing_answers": 3, "grouped_answers": ["num"]}
```
