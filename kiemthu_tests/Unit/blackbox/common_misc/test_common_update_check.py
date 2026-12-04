import datetime as dt
import re
import sys
from types import SimpleNamespace as NS

import pytest
import urllib3
from django.db import OperationalError
from django.utils.timezone import now
from freezegun import freeze_time

from pretalx.common.models.settings import GlobalSettings
from pretalx.common.update_check import get_database_info, update_check
from tests.factories import EventFactory

MOD = "pretalx.common.update_check."


def _conn(mocker, vendor, version=None, error=None):
    conn = mocker.patch(MOD + "connection")
    conn.vendor = vendor
    conn.get_database_version.side_effect = error
    conn.get_database_version.return_value = version
    return conn


@pytest.mark.parametrize(
    "vendor, version, expected",
    [
        ("sqlite", (3, 40, 0), "3.40.0"),
        ("postgresql", (16,), "16"),
        ("postgresql", (16, 2), "16.2"),
        ("sqlite", (3, 45, 1), "3.45.1"),
    ],
    ids=["U275-BB-01", "U275-BB-04", "U275-BB-05", "U275-BB-06"],
)
def test_get_database_info(mocker, vendor, version, expected):
    _conn(mocker, vendor, version)
    assert get_database_info() == {"type": vendor, "version": expected}


def test_U275_BB_02(mocker):
    _conn(mocker, "postgresql", error=OperationalError("x"))
    logger = mocker.patch(MOD + "logger")
    assert get_database_info() == {"type": "postgresql", "version": "unknown"}
    logger.debug.assert_called_once()


def test_U275_BB_03(mocker):
    class Broken:
        @property
        def vendor(self):
            raise Exception("boom")

    mocker.patch(MOD + "connection", Broken())
    assert get_database_info() == {"type": "unknown", "version": "unknown"}


def _gs():
    return GlobalSettings().settings


def _last(gs):
    # hierarkey có thể trả lại chuỗi ISO từ cache ngay sau khi set
    value = gs.update_check_last
    return dt.datetime.fromisoformat(value) if isinstance(value, str) else value


@pytest.fixture
def env(mocker, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["celery", "worker"])
    mocker.patch(MOD + "get_all_plugins", return_value=[NS(module="pretalx_pages", version="1.0")])
    gs = _gs()
    gs.set("update_check_enabled", True)
    gs.set("update_check_id", "abc")
    return NS(
        request=mocker.patch("urllib3.request"),
        email=mocker.patch(MOD + "send_update_notification_email"),
    )


def _respond(env, status=200, rdata=None):
    env.request.return_value = NS(status=status, json=lambda: rdata)



@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
def test_U076_BB_01(env):
    EventFactory(is_public=True)
    EventFactory(is_public=False)
    rdata = {"version": {"updatable": False}, "plugins": {}}
    _respond(env, rdata=rdata)
    update_check()
    args, kwargs = env.request.call_args
    assert args == ("POST", "https://pretalx.com/.update_check/")
    assert kwargs["timeout"] == 30 and kwargs["retries"] is False
    payload = kwargs["json"]
    assert payload["id"] == "abc"
    assert {"version", "python_version", "database"} <= payload.keys()
    assert payload["events"] == {"total": 2, "public": 1}
    assert payload["plugins"] == [{"name": "pretalx_pages", "version": "1.0"}]
    gs = _gs()
    assert _last(gs) == now()
    assert gs.update_check_result_warning is False
    assert gs.update_check_result == rdata
    env.email.assert_not_called()


@pytest.mark.django_db
def test_U076_BB_02(env):
    _gs().delete("update_check_id")
    rdata = {"version": {"updatable": True}, "plugins": {}}
    _respond(env, rdata=rdata)
    update_check()
    gs = _gs()
    assert re.fullmatch(r"[0-9a-f]{32}", gs.update_check_id)
    assert env.request.call_args.kwargs["json"]["id"] == gs.update_check_id
    assert gs.update_check_result_warning is True
    env.email.assert_called_once()
    assert gs.update_check_result == rdata


@pytest.mark.django_db
def test_U076_BB_03(env):
    rdata = {"version": {"updatable": False}, "plugins": {"p": {"updatable": True}}}
    _gs().set("update_check_result", rdata)
    _respond(env, rdata=rdata)
    update_check()
    assert _gs().update_check_result_warning is True
    env.email.assert_not_called()


@pytest.mark.django_db
def test_U076_BB_04(env):
    _gs().set("update_check_enabled", False)
    assert update_check() is None
    env.request.assert_not_called()
    assert _gs().update_check_last is None


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
def test_U076_BB_05(env, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["manage.py", "runserver"])
    update_check()
    gs = _gs()
    assert _last(gs) == now()
    assert gs.update_check_result == {"error": "development"}
    env.request.assert_not_called()


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
def test_U076_BB_06(env):
    env.request.side_effect = urllib3.exceptions.HTTPError
    update_check()
    gs = _gs()
    assert _last(gs) == now()
    assert gs.update_check_result == {"error": "unavailable"}


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
@pytest.mark.parametrize("status", [500, 199, 201], ids=["U076-BB-07", "U076-BB-10", "U076-BB-11"])
def test_update_check_http_error(env, status):
    _respond(env, status=status)
    update_check()
    gs = _gs()
    assert gs.update_check_result == {"error": "http_error"}
    assert _last(gs) == now()


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: update_check không kiểm tra cấu trúc phản hồi (KeyError 'plugins')", strict=True)
def test_U076_BB_08(env):
    _respond(env, rdata={"version": {"updatable": False}})
    update_check()
    assert "error" in _gs().update_check_result


@pytest.mark.django_db
def test_U076_BB_09(env):
    rdata = {"version": {"updatable": False}, "plugins": {}}
    _respond(env, rdata=rdata)
    update_check()
    gs = _gs()
    assert gs.update_check_result_warning is False
    assert gs.update_check_result == rdata
    env.email.assert_not_called()
