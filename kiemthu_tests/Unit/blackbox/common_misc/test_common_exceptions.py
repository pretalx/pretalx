from types import SimpleNamespace

import pytest
from django.utils.log import AdminEmailHandler

from pretalx.common.exceptions import PretalxAdminEmailHandler, PretalxCeleryExceptionReporter


@pytest.mark.parametrize(
    "celery_args, expected",
    [
        (([], {}), ""),
        ((5, None), "\nTask args: 5"),
        (None, ""),
        ((["a", "b"], {"x": 1}), "\nTask args: a, b\nTask kwargs: {'x': 1}"),
        ((["a"],), ""),
        ((["a"], {}, None), ""),
    ],
    ids=[
        "U150-BB-01",
        "U150-BB-02",
        "U150-BB-03",
        "U150-BB-06",
        "U150-BB-07",
        "U150-BB-08",
    ],
)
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


@pytest.mark.parametrize(
    "record, should_call_super",
    [
        (SimpleNamespace(), True),
        (SimpleNamespace(request=SimpleNamespace(path="/orga/event/")), True),
        (SimpleNamespace(request=SimpleNamespace(path="/500")), False),
        (SimpleNamespace(request=SimpleNamespace(path="/500/")), True),
        (SimpleNamespace(request=SimpleNamespace(path="/50")), True),
    ],
    ids=["U268-BB-01", "U268-BB-02", "U268-BB-03", "U268-BB-04", "U268-BB-05"],
)
def test_pretalx_admin_email_handler_emit(mocker, record, should_call_super):
    mock_super_emit = mocker.patch.object(AdminEmailHandler, "emit", return_value="sent")
    handler = PretalxAdminEmailHandler()
    result = handler.emit(record)
    if should_call_super:
        mock_super_emit.assert_called_once_with(record)
    else:
        assert result is None
        mock_super_emit.assert_not_called()
