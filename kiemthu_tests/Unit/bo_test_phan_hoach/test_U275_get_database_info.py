# U275 (get_database_info) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('vendor, version, expected', [('sqlite', (3, 40, 0), '3.40.0')], ids=['U275-BB-01'])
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
