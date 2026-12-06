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

def test_U158_BB_01():
    with timezone.override("Europe/Berlin"):
        start, end = _d(1, 8), _d(1, 10)
        result = str(datetimerange(start, end))
        assert result == _same_day(start, end)
        assert "10:00" in result or "10 a.m." in result

def test_U158_BB_02():
    with timezone.override("Europe/Berlin"):
        start, end = _d(1, 20), _d(1, 22, 30)
        assert str(datetimerange(start, end)) == _diff_day(start, end)

def test_U158_BB_03():
    with timezone.override("UTC"):
        start = _d(1, 10)
        assert datetimerange(start, None) == render_time(start, "SHORT_DATETIME_FORMAT")

def test_U158_BB_04():
    assert datetimerange(None, None) == ""

@pytest.mark.xfail(reason="NGHI LỖI: datetimerange không xử lý start=None", strict=True)
def test_U158_BB_05():
    end = _d(1, 10)
    result = str(datetimerange(None, end))
    assert result == "" or "time" in result

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('end, same_day', [(_d(1, 23, 59, 59), True), (_d(2, 0), False), (_d(2, 0, 0, 1), False)], ids=['U158-BB-06', 'U158-BB-07', 'U158-BB-08'])
def test_datetimerange_day_boundary(end, same_day):
    with timezone.override("UTC"):
        start = _d(1, 10)
        expected = _same_day(start, end) if same_day else _diff_day(start, end)
        assert str(datetimerange(start, end)) == expected
