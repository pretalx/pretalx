# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-018` (`Answer.answer_string`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/question.py` (dòng 533–556)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_018_Answer_answer_string.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 21`, `E = 29`, `V(G) = 10`, `C2 = 16/16 (100.0%)`)
- Số ca kiểm thử thực tế: **9 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-018-WB-01 | `START → 1 → 3 → 9 → 17 → 18 → EXIT ; START → 1 → 3 → 9 → 17 → 19 → EXIT` | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) |
| P2 | V2-018-WB-02 | `START → 1 → 2 → EXIT` | L534→L535 (Đúng) |
| P3 | V2-018-WB-03 | `START → 1 → 2 → EXIT` | L534→L535 (Đúng) |
| P4 | V2-018-WB-04 | `START → 1 → 2 → EXIT` | L534→L535 (Đúng) |
| P5 | V2-018-WB-05 | `START → 1 → 2 → EXIT` | L534→L535 (Đúng) |
| P6 | V2-018-WB-06 | `START → 1 → 3 → 4 → 5 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) |
| P7 | V2-018-WB-07 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) |
| P8 | V2-018-WB-08 | `START → 1 → 3 → 4 → 6 → 8 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) |
| P9 | V2-018-WB-09 | `START → 1 → 3 → 9 → 10 → 11 → 12 → EXIT ; START → 1 → 3 → 9 → 10 → 16 → EXIT ; START → 1 → 3 → 9 → 10 → 11 → 13 → 14 → 15 → EXIT ; START → 1 → 3 → 9 → 10 → 11 → 13 → 15 → EXIT` | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-018-WB-01 | P1 | `test_answer_string_file_and_choice_variants` | with_file = _make_answer('file', answer_file=SimpleNamespace(url='/media/upload.pdf')); without_file = _make_answer('file', answer_file=None); choices = _make_answer('choices', options=[SimpleNamespace(answer='Alpha'), … | assert Answer.answer_string.fget(with_file) == '/media/upload.pdf'; assert Answer.answer_string.fget(without_file) == ''; assert Answer.answer_string.fget(choices) == 'Alpha, Beta' | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) | Pass |
| V2-018-WB-02 | P2 | `test_answer_string_text_variants[number-42-42]` | Tham số (variant, answer, expected) = ('number', '42', '42'); obj = _make_answer(variant, answer=answer) | assert Answer.answer_string.fget(obj) == expected | L534→L535 (Đúng) | Pass |
| V2-018-WB-03 | P3 | `test_answer_string_text_variants[string--]` | Tham số (variant, answer, expected) = ('string', '', ''); obj = _make_answer(variant, answer=answer) | assert Answer.answer_string.fget(obj) == expected | L534→L535 (Đúng) | Pass |
| V2-018-WB-04 | P4 | `test_answer_string_text_variants[text-None-]` | Tham số (variant, answer, expected) = ('text', None, ''); obj = _make_answer(variant, answer=answer) | assert Answer.answer_string.fget(obj) == expected | L534→L535 (Đúng) | Pass |
| V2-018-WB-05 | P5 | `test_answer_string_text_variants[url-https://pretalx.com-https://pretalx.com]` | Tham số (variant, answer, expected) = ('url', 'https://pretalx.com', 'https://pretalx.com'); obj = _make_answer(variant, answer=answer) | assert Answer.answer_string.fget(obj) == expected | L534→L535 (Đúng) | Pass |
| V2-018-WB-06 | P6 | `test_answer_string_boolean_variant[True-Yes]` | Tham số (boolean_answer, expected) = (True, 'Yes'); obj = _make_answer('boolean', boolean_answer=boolean_answer) | assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) | Pass |
| V2-018-WB-07 | P7 | `test_answer_string_boolean_variant[False-No]` | Tham số (boolean_answer, expected) = (False, 'No'); obj = _make_answer('boolean', boolean_answer=boolean_answer) | assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) | Pass |
| V2-018-WB-08 | P8 | `test_answer_string_boolean_variant[None-]` | Tham số (boolean_answer, expected) = (None, ''); obj = _make_answer('boolean', boolean_answer=boolean_answer) | assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) | Pass |
| V2-018-WB-09 | P9 | `test_answer_string_date_and_datetime_variants` | date_obj = _make_answer('date', answer='2026-05-10'); naive_dt_obj = _make_answer('datetime', answer='2026-05-10T12:30:00'); aware_dt_obj = _make_answer('datetime', answer='2026-05-10T12:30:00+00:00') (+1 thiết lập) | assert Answer.answer_string.fget(date_obj); assert Answer.answer_string.fget(naive_dt_obj); assert Answer.answer_string.fget(aware_dt_obj) (+1 assert) | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_018_Answer_answer_string.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_018_Answer_answer_string.py
# U068 (Answer.answer_string) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from pretalx.submission.models.question import Answer


pytestmark = pytest.mark.unit

def _make_answer(
    variant,
    *,
    answer=None,
    boolean_answer=None,
    answer_file=None,
    options=(),
):
    return SimpleNamespace(
        question=SimpleNamespace(variant=variant),
        answer=answer,
        boolean_answer=boolean_answer,
        answer_file=answer_file,
        options=SimpleNamespace(all=lambda: options),
        event=SimpleNamespace(tz=ZoneInfo("UTC")),
    )


@pytest.mark.parametrize(
    ("variant", "answer", "expected"),
    (
        ("number", "42", "42"),
        ("string", "", ""),
        ("text", None, ""),
        ("url", "https://pretalx.com", "https://pretalx.com"),
    ),
)
def test_answer_string_text_variants(variant, answer, expected):
    obj = _make_answer(variant, answer=answer)

    assert Answer.answer_string.fget(obj) == expected


@pytest.mark.parametrize(
    ("boolean_answer", "expected"),
    (
        (True, "Yes"),
        (False, "No"),
        (None, ""),
    ),
)
def test_answer_string_boolean_variant(boolean_answer, expected):
    obj = _make_answer("boolean", boolean_answer=boolean_answer)

    assert str(Answer.answer_string.fget(obj)) == expected


def test_answer_string_date_and_datetime_variants():
    date_obj = _make_answer("date", answer="2026-05-10")
    naive_dt_obj = _make_answer("datetime", answer="2026-05-10T12:30:00")
    aware_dt_obj = _make_answer("datetime", answer="2026-05-10T12:30:00+00:00")
    invalid_obj = _make_answer("date", answer="not-a-date")

    assert Answer.answer_string.fget(date_obj)
    assert Answer.answer_string.fget(naive_dt_obj)
    assert Answer.answer_string.fget(aware_dt_obj)
    assert Answer.answer_string.fget(invalid_obj) == "not-a-date"


def test_answer_string_file_and_choice_variants():
    with_file = _make_answer(
        "file", answer_file=SimpleNamespace(url="/media/upload.pdf")
    )
    without_file = _make_answer("file", answer_file=None)
    choices = _make_answer(
        "choices",
        options=[SimpleNamespace(answer="Alpha"), SimpleNamespace(answer="Beta")],
    )

    assert Answer.answer_string.fget(with_file) == "/media/upload.pdf"
    assert Answer.answer_string.fget(without_file) == ""
    assert Answer.answer_string.fget(choices) == "Alpha, Beta"
```
