# V2-104 (check_celery) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, WARNING
from pretalx.common import checks


pytestmark = pytest.mark.unit


def test_c2_app_configs_truthy(settings):
    # Phủ L31→L32 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery([object()]) == []


def test_c2_always_eager_true(settings):
    # Phủ L31→L33 (Sai), L33→L36 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = True
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery(None) == []


def test_c2_no_result_backend(settings):
    # Phủ L31→L33 (Sai), L33→L38 (Sai), L39→L40 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = None
    errs = checks.check_celery(None)
    assert len(errs) == 1
    assert errs[0].level == ERROR
    assert errs[0].id == "pretalx.E001"


def test_c2_broker_ok_and_broker_oserror(settings, monkeypatch):
    # Phủ L39→L49 (Sai): nhánh try thành công và nhánh except OSError
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = "redis://localhost/0"

    ok_conn = SimpleNamespace(
        channel=lambda: SimpleNamespace(client=SimpleNamespace(llen=lambda q: 3))
    )
    monkeypatch.setattr(checks.app, "broker_connection", lambda: ok_conn)
    assert checks.check_celery(None) == []

    def fail_llen(q):
        raise OSError("broker down")

    fail_conn = SimpleNamespace(
        channel=lambda: SimpleNamespace(client=SimpleNamespace(llen=fail_llen))
    )
    monkeypatch.setattr(checks.app, "broker_connection", lambda: fail_conn)
    warns = checks.check_celery(None)
    assert len(warns) == 1
    assert warns[0].level == WARNING
    assert warns[0].id == "pretalx.W002"
    assert warns[0].hint == "broker down"
