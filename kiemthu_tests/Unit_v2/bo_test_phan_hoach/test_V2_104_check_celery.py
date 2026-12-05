"""V2-104 (check_celery) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `app_configs`, `settings.CELERY_TASK_ALWAYS_EAGER`, `settings.CELERY_RESULT_BACKEND`, Trạng thái kết nối broker (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-104 (check_celery) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, WARNING
from pretalx.common import checks


pytestmark = pytest.mark.unit


def test_V2_104_BB_01_non_empty_app_configs_returns_empty(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery(app_configs=[object()]) == []


def test_V2_104_BB_02_always_eager_returns_empty(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = True
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery(app_configs=None) == []


def test_V2_104_BB_03_missing_result_backend_returns_e001(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = ""
    result = checks.check_celery(app_configs=None)
    assert len(result) == 1
    assert result[0].level == ERROR
    assert result[0].id == "pretalx.E001"
    assert "#the-celery-section" in result[0].hint


def test_V2_104_BB_04_broker_connection_success_returns_empty(settings, monkeypatch):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = "redis://localhost:6379/1"
    llen_calls = []

    fake_client = SimpleNamespace(llen=lambda queue: llen_calls.append(queue) or 0)
    fake_channel = SimpleNamespace(client=fake_client)
    fake_conn = SimpleNamespace(channel=lambda: fake_channel)
    monkeypatch.setattr(checks.app, "broker_connection", lambda: fake_conn)

    assert checks.check_celery(app_configs=[]) == []
    assert llen_calls == ["celery"]


def test_V2_104_BB_05_broker_oserror_returns_w002(settings, monkeypatch):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = "redis://localhost:6379/1"

    def raise_oserror():
        raise OSError("Connection refused")

    monkeypatch.setattr(checks.app, "broker_connection", raise_oserror)

    result = checks.check_celery(app_configs=None)
    assert len(result) == 1
    assert result[0].level == WARNING
    assert result[0].id == "pretalx.W002"
    assert result[0].hint == "Connection refused"
