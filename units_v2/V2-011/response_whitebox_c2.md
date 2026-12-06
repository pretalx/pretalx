# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-011` (`QuestionColumn.value`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 527–557)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_011_QuestionColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 37`, `V(G) = 13`, `C2 = 20/20 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-011-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → 4 → EXIT ; START → 1 → 3 → 5 → 6 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 13 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 19 → 20 → 21 → 22 → 23 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 14 → 15 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 14 → 16 → 17 → 18 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 14 → 16 → 18 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 19 → 24 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 19 → 20 → 22 → 24 → EXIT` | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-011-WB-01 | P1 | `test_question_column_value_variants` | tz = dt.timezone(dt.timedelta(hours=2)); event = SimpleNamespace(tz=tz); question = SimpleNamespace(id=7) (+13 thiết lập) | assert eval_answer(None) is None; assert eval_answer(mc_answer) == ['A', 'B']; assert eval_answer(bool_answer) is True (+10 assert) | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_011_QuestionColumn_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_011_QuestionColumn_value.py
# U027 (QuestionColumn.value) — Bộ test Hộp trắng (C2)
import datetime as dt
from decimal import Decimal
from types import SimpleNamespace
import pytest
from django.db.models import F
from django.db.models.functions import Lower
from django.template import Context, Template
from django.utils import timezone as dj_timezone
from pretalx.common.tables import columns
from pretalx.submission.enums import QuestionTarget


pytestmark = pytest.mark.unit

class _BaseColumn:
    def __init__(self, *args, order_by=None, **kwargs):
        self.super_order_by = order_by
        self.super_kwargs = kwargs

class _FunctionOrderColumn(columns.FunctionOrderMixin, _BaseColumn):
    pass


def test_question_column_value_variants(monkeypatch):
    monkeypatch.setattr(columns, "get_base_url", lambda event: "https://example.com")
    tz = dt.timezone(dt.timedelta(hours=2))
    event = SimpleNamespace(tz=tz)
    question = SimpleNamespace(id=7)
    col = columns.QuestionColumn(question=question)

    def eval_answer(answer):
        table = SimpleNamespace(
            event=event,
            get_answer_for_question=lambda record, qid: answer,
        )
        return col.value(SimpleNamespace(), table)

    assert eval_answer(None) is None

    mc_answer = SimpleNamespace(
        question=SimpleNamespace(variant="multiple_choice"),
        options=SimpleNamespace(
            all=lambda: [SimpleNamespace(answer="A"), SimpleNamespace(answer="B")]
        ),
    )
    assert eval_answer(mc_answer) == ["A", "B"]

    bool_answer = SimpleNamespace(
        question=SimpleNamespace(variant="boolean"),
        boolean_answer=True,
    )
    assert eval_answer(bool_answer) is True

    file_empty = SimpleNamespace(
        question=SimpleNamespace(variant="file"),
        answer_file=None,
    )
    assert eval_answer(file_empty) is None

    file_present = SimpleNamespace(
        question=SimpleNamespace(variant="file"),
        answer_file=SimpleNamespace(url="/media/a.pdf"),
    )
    assert eval_answer(file_present) == "https://example.com/media/a.pdf"

    bad_date = SimpleNamespace(
        question=SimpleNamespace(variant="date"),
        answer="not-a-date",
        answer_string="fallback",
    )
    assert eval_answer(bad_date) == "fallback"

    good_date = SimpleNamespace(
        question=SimpleNamespace(variant="date"),
        answer="2025-05-01T12:30:00",
        answer_string="",
    )
    assert eval_answer(good_date) == dt.date(2025, 5, 1)

    naive_dt = SimpleNamespace(
        question=SimpleNamespace(variant="datetime"),
        answer="2025-05-01T12:30:00",
        answer_string="",
    )
    assert eval_answer(naive_dt) == dt.datetime(2025, 5, 1, 12, 30, tzinfo=tz)

    aware_dt = SimpleNamespace(
        question=SimpleNamespace(variant="datetime"),
        answer="2025-05-01T12:30:00+00:00",
        answer_string="",
    )
    assert eval_answer(aware_dt) == dt.datetime(
        2025, 5, 1, 12, 30, tzinfo=dt.timezone.utc
    )

    good_num = SimpleNamespace(
        question=SimpleNamespace(variant="number"),
        answer="12.5",
        answer_string="12.5",
    )
    assert eval_answer(good_num) == Decimal("12.5")

    bad_num = SimpleNamespace(
        question=SimpleNamespace(variant="number"),
        answer="nope",
        answer_string="nope",
    )
    assert eval_answer(bad_num) == "nope"

    inf_num = SimpleNamespace(
        question=SimpleNamespace(variant="number"),
        answer="Infinity",
        answer_string="",
    )
    assert eval_answer(inf_num) is None

    text_answer = SimpleNamespace(
        question=SimpleNamespace(variant="text"),
        answer_string="hello",
    )
    assert eval_answer(text_answer) == "hello"
```
