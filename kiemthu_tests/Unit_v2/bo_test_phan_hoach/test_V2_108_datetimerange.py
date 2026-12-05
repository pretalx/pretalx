"""V2-108 (datetimerange) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: cùng ngày (theo timezone hiện hành), start / end có giá trị (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U158 (datetimerange) — Bộ test Phân hoạch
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
