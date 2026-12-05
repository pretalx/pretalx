"""V2-108 (datetimerange) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: cùng ngày (theo timezone hiện hành) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U158 (datetimerange) — Bộ test Biên & Cận biên


import datetime as dt


import pytest


from django.template.defaultfilters import date as date_filter


from django.utils import timezone


from pretalx.common.templatetags.datetimerange import datetimerange, render_time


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


@pytest.mark.parametrize('end, same_day', [(_d(1, 23, 59, 59), True), (_d(2, 0), False)], ids=['U158-BB-06', 'U158-BB-07'])
def test_datetimerange_day_boundary(end, same_day):
    with timezone.override("UTC"):
        start = _d(1, 10)
        expected = _same_day(start, end) if same_day else _diff_day(start, end)
        assert str(datetimerange(start, end)) == expected
