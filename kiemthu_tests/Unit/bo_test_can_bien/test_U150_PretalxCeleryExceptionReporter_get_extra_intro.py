# U150 (PretalxCeleryExceptionReporter.get_extra_intro) — Bộ test Cận biên
from types import SimpleNamespace
import pytest
from django.utils.log import AdminEmailHandler
from pretalx.common.exceptions import PretalxAdminEmailHandler, PretalxCeleryExceptionReporter


@pytest.mark.parametrize('celery_args, expected', [((['a'],), ''), ((['a'], {}, None), '')], ids=['U150-BB-07', 'U150-BB-08'])
def test_celery_exception_reporter_get_extra_intro(celery_args, expected):
    reporter = PretalxCeleryExceptionReporter(None, None, None, None, celery_args=celery_args)
    assert reporter.get_extra_intro() == expected
