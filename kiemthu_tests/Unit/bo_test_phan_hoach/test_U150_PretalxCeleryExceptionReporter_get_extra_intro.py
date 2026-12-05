# U150 (PretalxCeleryExceptionReporter.get_extra_intro) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.utils.log import AdminEmailHandler
from pretalx.common.exceptions import PretalxAdminEmailHandler, PretalxCeleryExceptionReporter


@pytest.mark.parametrize('celery_args, expected', [(([], {}), ''), ((5, None), '\nTask args: 5'), (None, '')], ids=['U150-BB-01', 'U150-BB-02', 'U150-BB-03'])
def test_celery_exception_reporter_get_extra_intro(celery_args, expected):
    reporter = PretalxCeleryExceptionReporter(None, None, None, None, celery_args=celery_args)
    assert reporter.get_extra_intro() == expected


@pytest.mark.xfail(reason="NGHI LỖI: tham số task kiểu int (pk) làm hỏng báo cáo lỗi", strict=True)
def test_U150_BB_04():
    reporter = PretalxCeleryExceptionReporter(None, None, None, None, celery_args=([1, 2], {}))
    assert reporter.get_extra_intro() == "\nTask args: 1, 2"


@pytest.mark.xfail(reason="NGHI LỖI: chuỗi bị coi là iterable", strict=True)
def test_U150_BB_05():
    reporter = PretalxCeleryExceptionReporter(None, None, None, None, celery_args=("abc", {}))
    assert reporter.get_extra_intro() == "\nTask args: abc"
