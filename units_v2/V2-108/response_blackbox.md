# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-108` (`datetimerange`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/templatetags/datetimerange.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_108_datetimerange.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm kết thúc (end) | Ngày giờ (bước nhảy 1 giây) | 2025-05-01 12:00:00 UTC | 2025-05-01 23:59:59 UTC (biên - 1 giây, cùng ngày), 2025-05-02 00:00:00 UTC (biên sang ngày kế), 2025-05-02 00:00:01 UTC (biên + 1 giây, khác ngày) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Thời điểm bắt đầu (start), Múi giờ hiện tại (timezone).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời điểm bắt đầu (start) | P1: có giá trị datetime; P2: rỗng (None) khi end cũng rỗng | P3: rỗng (None) khi end có giá trị (ném AttributeError) |
| Thời điểm kết thúc (end) | P1: rỗng (None); P2: cùng ngày với start theo múi giờ hiện tại; P3: khác ngày với start theo múi giờ hiện tại | — |
| Múi giờ hiện tại (timezone) | P1: UTC; P2: múi giờ lệch (ví dụ Europe/Berlin làm đổi ngày khi quy đổi) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-108-BB-01` | Phân hoạch | start: P1; end: P2; timezone: P2 | activate timezone 'Europe/Berlin' | start=2025-05-01 08:00 UTC, end=2025-05-01 10:00 UTC | '<span class="timerange-block">{SHORT_DATE} {time 10:00}–{time 12:00}</span>' (separator '–' không khoảng trắng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-02` | Phân hoạch | start: P1; end: P3; timezone: P2 | activate 'Europe/Berlin' (UTC+2) | start=2025-05-01 20:00 UTC, end=2025-05-01 22:30 UTC | Ngày local khác (01/05 22:00 và 02/05 00:30) → dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-03` | Phân hoạch | start: P1; end: P1; timezone: P1 | timezone UTC | start=2025-05-01 10:00 UTC, end=None | Trả về render_time(start,'SHORT_DATETIME_FORMAT') (thẻ <time> chứa ngày giờ ngắn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-04` | Phân hoạch | start: P2; end: P1 | - | datetimerange(None, None) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-05` | Phân hoạch | start: P3; end: có giá trị | - | start=None, end=2025-05-01 10:00 | Mong đợi chỉ hiển thị end hoặc ''; thực tế ném AttributeError ('NoneType' object has no attribute 'astimezone') [NGHI LỖI: không xử lý start None] | Fail (NGHI LỖI: datetimerange không xử lý start=None) | **Fail** |
| `V2-108-BB-06` | Cận biên | end = 2025-05-01 23:59:59 (biên - 1 giây cùng ngày) | timezone UTC | start=2025-05-01 10:00, end=2025-05-01 23:59:59 | Dùng định dạng cùng ngày, separator '–' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-07` | Biên | end = 2025-05-02 00:00:00 (biên sang ngày kế) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:00 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-08` | Cận biên | end = 2025-05-02 00:00:01 (biên + 1 giây khác ngày) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:01 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_108_datetimerange.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_108_datetimerange.py
"""V2-108 (datetimerange) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): thời điểm kết thúc (end)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): thời điểm bắt đầu (start), múi giờ hiện tại (timezone)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import pytest
from django.template.defaultfilters import date as date_filter
from django.utils import timezone
from pretalx.common.templatetags.datetimerange import datetimerange, render_time

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

UTC = dt.UTC

def _d(day, hour, minute=0, second=0):
    return dt.datetime(2025, 5, day, hour, minute, second, tzinfo=UTC)

def _same_day(start, end):
    s = start.astimezone(timezone.get_current_timezone())
    return (
        f'<span class="timerange-block">{date_filter(s, "SHORT_DATE_FORMAT")} '
        f'{render_time(start, "TIME_FORMAT")}–{render_time(end, "TIME_FORMAT")}</span>'
    )

def _diff_day(start, end):
    return (
        f'<span class="timerange-block">{render_time(start, "SHORT_DATETIME_FORMAT")}'
        f' – {render_time(end, "SHORT_DATETIME_FORMAT")}</span>'
    )

def test_V2_108_BB_01():
    with timezone.override("Europe/Berlin"):
        start, end = _d(1, 8), _d(1, 10)
        result = str(datetimerange(start, end))
        assert result == _same_day(start, end)
        assert "10:00" in result or "10 a.m." in result

def test_V2_108_BB_02():
    with timezone.override("Europe/Berlin"):
        start, end = _d(1, 20), _d(1, 22, 30)
        assert str(datetimerange(start, end)) == _diff_day(start, end)

def test_V2_108_BB_03():
    with timezone.override("UTC"):
        start = _d(1, 10)
        assert datetimerange(start, None) == render_time(start, "SHORT_DATETIME_FORMAT")

def test_V2_108_BB_04():
    assert datetimerange(None, None) == ""

# NGHI LỖI: datetimerange không xử lý start=None
def test_V2_108_BB_05():
    end = _d(1, 10)
    result = str(datetimerange(None, end))
    assert result == "" or "time" in result

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('end, same_day', [(_d(1, 23, 59, 59), True), (_d(2, 0), False), (_d(2, 0, 0, 1), False)], ids=['V2-108-BB-06', 'V2-108-BB-07', 'V2-108-BB-08'])
def test_datetimerange_day_boundary(end, same_day):
    with timezone.override("UTC"):
        start = _d(1, 10)
        expected = _same_day(start, end) if same_day else _diff_day(start, end)
        assert str(datetimerange(start, end)) == expected
```
