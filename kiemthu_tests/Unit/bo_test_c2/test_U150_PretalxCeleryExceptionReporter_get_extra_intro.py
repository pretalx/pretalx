# U150 (PretalxCeleryExceptionReporter.get_extra_intro) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.utils.log import AdminEmailHandler
from pretalx.common.exceptions import (
    PretalxAdminEmailHandler,
    PretalxCeleryExceptionReporter,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("celery_args", "expected"),
    (
        (None, ""),
        (("only-one",), ""),
        (([], {}), ""),
        ((["a", "b"], {"k": "v"}), "\nTask args: a, b\nTask kwargs: {'k': 'v'}"),
        ((42, {}), "\nTask args: 42"),
    ),
)
def test_celery_exception_reporter_get_extra_intro(celery_args, expected):
    reporter = PretalxCeleryExceptionReporter(
        request=None,
        exc_type=None,
        exc_value=None,
        tb=None,
        task_id="task-1",
        celery_args=celery_args,
    )

    assert reporter.get_extra_intro() == expected
