# U076 (update_check) — Bộ test Biên & Cận biên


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


@pytest.mark.django_db
def test_U076_BB_09(env):
    rdata = {"version": {"updatable": False}, "plugins": {}}
    _respond(env, rdata=rdata)
    update_check()
    gs = _gs()
    assert gs.update_check_result_warning is False
    assert gs.update_check_result == rdata
    env.email.assert_not_called()


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
@pytest.mark.parametrize('status', [199, 201], ids=['U076-BB-10', 'U076-BB-11'])
def test_update_check_http_error(env, status):
    _respond(env, status=status)
    update_check()
    gs = _gs()
    assert gs.update_check_result == {"error": "http_error"}
    assert _last(gs) == now()
