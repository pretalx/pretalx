# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-018` (`Answer.answer_string`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_018_Answer_answer_string.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn (options) | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | 0, 1, 2 lựa chọn (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Loại câu hỏi (question.variant), Nội dung trả lời (answer), Câu trả lời đúng/sai (boolean_answer), Múi giờ chuỗi ngày giờ, Tệp đính kèm (answer_file).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Loại câu hỏi (question.variant) | P1: number/string/text/url; P2: boolean; P3: date; P4: datetime; P5: file; P6: choices/multiple_choice | — |
| Nội dung trả lời (answer) | P1: có giá trị; P2: None hoặc chuỗi rỗng | P3: chuỗi ngày không hợp lệ (khi loại câu hỏi là date/datetime) |
| Câu trả lời đúng/sai (boolean_answer) | P1: True; P2: False; P3: None | — |
| Múi giờ chuỗi ngày giờ | P1: có múi giờ (aware); P2: không có múi giờ (naive) | — |
| Tệp đính kèm (answer_file) | P1: có tệp; P2: không có tệp | — |
| Số lựa chọn (options) | P1: 0 lựa chọn; P2: từ 1 lựa chọn trở lên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-018-BB-01` | Phân hoạch | variant: P1; answer: P1 | Q string | answer='hello' | 'hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-02` | Phân hoạch | variant: P1; answer: P2 | Q number | answer=None | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-03` | Phân hoạch | variant: P2; boolean_answer: P1 | Q boolean | boolean_answer=True | 'Yes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-04` | Phân hoạch | variant: P2; boolean_answer: P2 | Q boolean | boolean_answer=False | 'No' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-05` | Phân hoạch | variant: P2; boolean_answer: P3 | Q boolean | boolean_answer=None | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-06` | Phân hoạch | variant: P3; answer: P1 | Q date, locale en | answer='2026-03-05' | date_format(2026-03-05,'SHORT_DATE_FORMAT') vd '03/05/2026' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-07` | Phân hoạch | variant: P4; answer: P1; datetime tz: P1 | Q datetime, event tz Europe/Berlin | answer='2026-03-05T10:00:00+00:00' | Chuỗi SHORT_DATETIME_FORMAT của 2026-03-05 11:00 (Berlin) | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-08` | Phân hoạch | variant: P4; answer: P1; datetime tz: P2 | event tz Europe/Berlin | answer='2026-03-05T10:00:00' | Hiểu là 10:00 Berlin -> SHORT_DATETIME_FORMAT 2026-03-05 10:00 | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-09` | Phân hoạch | variant: P5; answer_file: P1 | Q file | answer_file='q/x.pdf' | URL file (vd '/media/q/x.pdf') | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-10` | Phân hoạch | variant: P5; answer_file: P2 | Q file | không có answer_file | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-11` | Phân hoạch | variant: P6; options: P2 | Q choices | options A('Red') | 'Red' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-12` | Phân hoạch | variant: P3; answer: P2 | Q date | answer=None | fromisoformat('None') lỗi -> trả về None thay vì '' [NGHI LỖI: answer_string trả None, không phải chuỗi] | Fail (NGHI LỖI: answer_string trả None, không phải chuỗi) | **Fail** |
| `V2-018-BB-13` | Phân hoạch | answer: P3 | Q date | answer='not-a-date' | Trả về nguyên 'not-a-date' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-14` | Biên | options: 0 (P1) | Q choices | không option | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-018-BB-15` | Cận biên | options: 2 (P2) | Q multiple_choice | options A('Red'), B('Blue') | 'Red, Blue' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_018_Answer_answer_string.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_018_Answer_answer_string.py
"""V2-018 (Answer.answer_string) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): options
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): question.variant, answer (text), boolean_answer, datetime answer có tz, answer_file
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import zoneinfo
from types import SimpleNamespace

import pytest
from django.conf import settings
from django.utils import translation
from django.utils.formats import date_format

from pretalx.submission.models.question import Answer


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

BERLIN = zoneinfo.ZoneInfo("Europe/Berlin")


class _StubAnswer:
    event = property(Answer.event.func)
    boolean_answer = property(Answer.boolean_answer.func)
    answer_string = Answer.answer_string

    def __init__(self, variant, *, answer=None, answer_file=None, options=()):
        self.question = SimpleNamespace(
            variant=variant, event=SimpleNamespace(tz=BERLIN)
        )
        self.answer = answer
        self.answer_file = (
            SimpleNamespace(url=f"{settings.MEDIA_URL}{answer_file}")
            if answer_file
            else None
        )
        option_objs = [SimpleNamespace(answer=label) for label in options]
        self.options = SimpleNamespace(all=lambda: option_objs)


@pytest.fixture
def make_answer():
    def _make(variant, **kwargs):
        return _StubAnswer(variant, **kwargs)

    return _make


@pytest.mark.parametrize(
    "variant, kwargs, expected",
    [
        ("string", {"answer": "hello"}, "hello"),
        ("number", {"answer": None}, ""),
        ("boolean", {"answer": "True"}, "Yes"),
        ("boolean", {"answer": "False"}, "No"),
        ("boolean", {"answer": None}, ""),
        ("file", {}, ""),
        ("date", {"answer": "not-a-date"}, "not-a-date"),
    ],
    ids=[
        "V2-018-BB-01",
        "V2-018-BB-02",
        "V2-018-BB-03",
        "V2-018-BB-04",
        "V2-018-BB-05",
        "V2-018-BB-10",
        "V2-018-BB-13",
    ],
)
def test_answer_string_simple(make_answer, variant, kwargs, expected):
    with translation.override("en"):
        assert str(make_answer(variant, **kwargs).answer_string) == expected


def test_V2_018_BB_06(make_answer):
    with translation.override("en"):
        result = make_answer("date", answer="2026-03-05").answer_string
        assert result == date_format(dt.date(2026, 3, 5), "SHORT_DATE_FORMAT")


@pytest.mark.parametrize(
    "answer",
    ["2026-03-05T10:00:00+00:00", "2026-03-05T10:00:00"],
    ids=["V2-018-BB-07", "V2-018-BB-08"],
)
def test_answer_string_datetime(make_answer, answer):
    hour = 11 if "+" in answer else 10
    expected_dt = dt.datetime(2026, 3, 5, hour, 0, tzinfo=BERLIN)
    with translation.override("en"):
        result = make_answer("datetime", answer=answer).answer_string
        assert result == date_format(expected_dt, "SHORT_DATETIME_FORMAT")


def test_V2_018_BB_09(make_answer):
    answer = make_answer("file", answer_file="q/x.pdf")
    assert answer.answer_string == f"{settings.MEDIA_URL}q/x.pdf"


@pytest.mark.parametrize(
    "variant, labels, expected", [("choices", ["Red"], "Red")], ids=["V2-018-BB-11"]
)
def test_answer_string_options(make_answer, variant, labels, expected):
    answer = make_answer(variant, answer="", options=labels)
    assert answer.answer_string == expected


# NGHI LỖI: answer_string trả None, không phải chuỗi
def test_V2_018_BB_12(make_answer):
    assert make_answer("date", answer=None).answer_string == ""


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "variant, labels, expected",
    [("choices", [], ""), ("multiple_choice", ["Red", "Blue"], "Red, Blue")],
    ids=["V2-018-BB-14", "V2-018-BB-15"],
)
def test_answer_string_options_bva(make_answer, variant, labels, expected):
    answer = make_answer(variant, answer="", options=labels)
    assert answer.answer_string == expected
```
