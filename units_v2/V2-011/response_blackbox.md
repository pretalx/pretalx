# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-011` (`QuestionColumn.value`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_011_QuestionColumn_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Answer | P1: có; P2: None | — |
| Variant | P1: multiple_choice; P2: boolean; P3: file; P4: date; P5: datetime; P6: number; P7: text/string khác | — |
| Answer_file (file) | P1: có; P2: rỗng | — |
| Answer.answer (date/datetime) | P1: chuỗi ISO hợp lệ (naive/aware) | P2: không parse được |
| Answer.answer (number) | P1: số hữu hạn | P2: không phải số; P3: NaN/Infinity |
| Answer_string | P1: khác rỗng; P2: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-011-BB-01` | Phân hoạch | answer: P2 | table.get_answer_for_question trả None | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-02` | Phân hoạch | answer: P1; variant: P1 | options ['A','B'] | column.value(record, table) | ['A','B'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-03` | Phân hoạch | variant: P2 | boolean_answer=True | column.value(record, table) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-04` | Phân hoạch | variant: P3; answer_file: P1 | answer_file.url='/media/a.pdf', base url 'https://x.org' | column.value(record, table) | 'https://x.org/media/a.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-05` | Phân hoạch | variant: P3; answer_file: P2 | answer_file rỗng | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-06` | Phân hoạch | variant: P4; answer.answer (date/datetime): P1 | answer='2024-05-01' | column.value(record, table) | date(2024,5,1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-07` | Phân hoạch | variant: P5; answer.answer (date/datetime): P1 | answer='2024-05-01T10:00:00', event.tz=Europe/Berlin | column.value(record, table) | datetime 2024-05-01 10:00 tzinfo=Europe/Berlin | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-08` | Phân hoạch | variant: P6; answer.answer (number): P1 | answer='12.5' | column.value(record, table) | Decimal('12.5') | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-09` | Phân hoạch | variant: P7; answer_string: P1 | variant text, answer_string='Xin chào' | column.value(record, table) | 'Xin chào' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-10` | Phân hoạch | variant: P7; answer_string: P2 | variant text, answer_string='' | column.value(record, table) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-11` | Phân hoạch | answer.answer (date/datetime): P2 | variant date, answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-12` | Phân hoạch | answer.answer (number): P2 | answer='abc', answer_string='abc' | column.value(record, table) | 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-13` | Phân hoạch | answer.answer (number): P3 | answer='NaN', answer_string='NaN' | column.value(record, table) | 'NaN' (không trả Decimal không hữu hạn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-011-BB-14` | Phân hoạch | answer.answer (number): P2 | variant number, answer=None (không phải chuỗi số) | column.value(record, table) | kỳ vọng None; thực tế TypeError từ Decimal(None) (chỉ bắt InvalidOperation) [NGHI LỖI] | Fail (NGHI LỖI: Decimal(None) gây TypeError (chỉ bắt InvalidOperation)) | **Fail** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_011_QuestionColumn_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_011_QuestionColumn_value.py
"""V2-011 (QuestionColumn.value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, record, table] → answer, Input [self, record, table] → variant, answer_file (file), Input [self, record, table] → answer.answer (date/datetime), Input [self, record, table] → answer.answer (number), answer_string
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt

from decimal import Decimal

from types import SimpleNamespace

from zoneinfo import ZoneInfo

import pytest

from django.db.models import F

from django.db.models.functions import Lower, Upper

from django.template import Context

from pretalx.common.tables.columns import (
    ActionsColumn,
    ColourColumn,
    QuestionColumn,
    SortableColumn,
    TemplateColumn,
)

from pretalx.person.models import User

from pretalx.submission.models import Review, Submission

def _order(col):
    return tuple(str(o) for o in col.order_by) if col.order_by else ()

LOWER_TITLE = Lower("title")

NESTED = Lower(Upper("title"))

class _Track:
    color = "#f00"

    def __str__(self):
        return "Web"

BOUND = SimpleNamespace(default=None)

ROW = SimpleNamespace(row_counter=0)

def _record(pk=1):
    urls = SimpleNamespace(edit="/e/1", delete="/d/1", send="/s/1")
    return SimpleNamespace(pk=pk, urls=urls)

def _table(**kwargs):
    kwargs.setdefault("has_update_permission", True)
    kwargs.setdefault("has_delete_permission", True)
    kwargs.setdefault("context", {})
    return SimpleNamespace(**kwargs)

def _answer(variant, **kwargs):
    kwargs.setdefault("answer", None)
    kwargs.setdefault("answer_string", "")
    return SimpleNamespace(question=SimpleNamespace(variant=variant), **kwargs)

def _value(answer, event=None):
    table = SimpleNamespace(get_answer_for_question=lambda r, q: answer, event=event)
    return QuestionColumn(question=SimpleNamespace(id=1)).value(object(), table)

def test_V2_011_BB_01():
    assert _value(None) is None

def test_V2_011_BB_02():
    options = [SimpleNamespace(answer="A"), SimpleNamespace(answer="B")]
    answer = _answer("multiple_choice", options=SimpleNamespace(all=lambda: options))
    assert _value(answer) == ["A", "B"]

def test_V2_011_BB_03():
    assert _value(_answer("boolean", boolean_answer=True)) is True

def test_V2_011_BB_04(mocker):
    mocker.patch("pretalx.common.tables.columns.get_base_url", return_value="https://x.org")
    answer = _answer("file", answer_file=SimpleNamespace(url="/media/a.pdf"))
    assert _value(answer, event=object()) == "https://x.org/media/a.pdf"

def test_V2_011_BB_05():
    assert _value(_answer("file", answer_file=None)) is None

def test_V2_011_BB_06():
    assert _value(_answer("date", answer="2024-05-01")) == dt.date(2024, 5, 1)

def test_V2_011_BB_07():
    tz = ZoneInfo("Europe/Berlin")
    result = _value(_answer("datetime", answer="2024-05-01T10:00:00"), SimpleNamespace(tz=tz))
    assert result == dt.datetime(2024, 5, 1, 10, 0, tzinfo=tz)
    assert result.tzinfo is tz

@pytest.mark.parametrize(
    "variant, answer, answer_string, expected",
    [
        ("number", "12.5", "12.5", Decimal("12.5")),
        ("text", "Xin chào", "Xin chào", "Xin chào"),
        ("text", "", "", None),
        ("date", "abc", "abc", "abc"),
        ("number", "abc", "abc", "abc"),
        ("number", "NaN", "NaN", "NaN"),
    ],
    ids=[
        "V2-011-BB-08",
        "V2-011-BB-09",
        "V2-011-BB-10",
        "V2-011-BB-11",
        "V2-011-BB-12",
        "V2-011-BB-13",
    ],
)
def test_question_value_scalar(variant, answer, answer_string, expected):
    result = _value(_answer(variant, answer=answer, answer_string=answer_string))
    assert result == expected
    assert type(result) is type(expected)

# NGHI LỖI: Decimal(None) gây TypeError (chỉ bắt InvalidOperation)
def test_V2_011_BB_14():
    assert _value(_answer("number", answer=None)) is None
```
