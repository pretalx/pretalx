import sys
from types import SimpleNamespace

import pytest
import urllib3

from pretalx.common import update_check as uc

pytestmark = pytest.mark.unit


class _DummySettingsHolder:
    def __init__(self, **initial):
        self._data = {
            "update_check_enabled": True,
            "update_check_id": "existing-id",
            "update_check_result": None,
            "update_check_last": None,
            "update_check_result_warning": None,
        }
        self._data.update(initial)
        self.set_calls = []

    def __getattr__(self, name):
        return self._data.get(name)

    def set(self, key, value):
        self._data[key] = value
        self.set_calls.append((key, value))


def _patch_update_check_env(monkeypatch, holder):
    monkeypatch.setattr(uc, "GlobalSettings", lambda: SimpleNamespace(settings=holder))
    monkeypatch.setattr(uc, "now", lambda: "NOW")
    monkeypatch.setattr(
        uc,
        "Event",
        SimpleNamespace(
            objects=SimpleNamespace(
                count=lambda: 5,
                filter=lambda **kwargs: SimpleNamespace(count=lambda: 2),
            )
        ),
    )
    monkeypatch.setattr(
        uc,
        "get_all_plugins",
        lambda: [SimpleNamespace(module="plugin.one", version="1.0.0")],
    )
    monkeypatch.setattr(
        uc,
        "get_database_info",
        lambda: {"type": "sqlite", "version": "3.40.0"},
    )


def test_get_database_info_success(monkeypatch):
    monkeypatch.setattr(
        uc,
        "connection",
        SimpleNamespace(vendor="postgresql", get_database_version=lambda: (16, 2)),
    )

    assert uc.get_database_info() == {"type": "postgresql", "version": "16.2"}


def test_get_database_info_falls_back_on_exception(monkeypatch):
    def _fail():
        raise RuntimeError("no db")

    monkeypatch.setattr(
        uc,
        "connection",
        SimpleNamespace(vendor="sqlite", get_database_version=_fail),
    )

    assert uc.get_database_info() == {"type": "sqlite", "version": "unknown"}


def test_update_check_returns_early_when_disabled(monkeypatch):
    holder = _DummySettingsHolder(update_check_enabled=False)
    monkeypatch.setattr(uc, "GlobalSettings", lambda: SimpleNamespace(settings=holder))

    uc.update_check()

    assert holder.set_calls == []


def test_update_check_sets_id_and_stops_in_devserver(monkeypatch):
    holder = _DummySettingsHolder(update_check_id=None)
    monkeypatch.setattr(uc, "GlobalSettings", lambda: SimpleNamespace(settings=holder))
    monkeypatch.setattr(uc, "now", lambda: "NOW")
    monkeypatch.setattr(sys, "argv", ["manage.py", "runserver"])

    uc.update_check()

    assert holder.update_check_id is not None
    assert ("update_check_result", {"error": "development"}) in holder.set_calls


def test_update_check_handles_http_exception(monkeypatch):
    holder = _DummySettingsHolder()
    _patch_update_check_env(monkeypatch, holder)
    monkeypatch.setattr(sys, "argv", ["celery"])

    def _raise_http(*args, **kwargs):
        raise urllib3.exceptions.HTTPError("network down")

    monkeypatch.setattr(uc.urllib3, "request", _raise_http)

    uc.update_check()

    assert ("update_check_result", {"error": "unavailable"}) in holder.set_calls


def test_update_check_handles_non_200_response(monkeypatch):
    holder = _DummySettingsHolder()
    _patch_update_check_env(monkeypatch, holder)
    monkeypatch.setattr(sys, "argv", ["celery"])
    monkeypatch.setattr(uc.urllib3, "request", lambda *a, **kw: SimpleNamespace(status=503))

    uc.update_check()

    assert ("update_check_result", {"error": "http_error"}) in holder.set_calls


@pytest.mark.parametrize(
    ("rdata", "previous_result", "expect_email", "expect_warning"),
    (
        (
            {"version": {"updatable": True}, "plugins": {}},
            None,
            True,
            True,
        ),
        (
            {"version": {"updatable": False}, "plugins": {"p1": {"updatable": True}}},
            {"version": {"updatable": False}, "plugins": {"p1": {"updatable": True}}},
            False,
            True,
        ),
        (
            {"version": {"updatable": False}, "plugins": {"p1": {"updatable": False}}},
            None,
            False,
            False,
        ),
    ),
)
def test_update_check_200_response_branches(
    monkeypatch, rdata, previous_result, expect_email, expect_warning
):
    holder = _DummySettingsHolder(update_check_result=previous_result)
    _patch_update_check_env(monkeypatch, holder)
    monkeypatch.setattr(sys, "argv", ["celery"])
    monkeypatch.setattr(
        uc.urllib3,
        "request",
        lambda *a, **kw: SimpleNamespace(status=200, json=lambda: rdata),
    )
    notified = []
    monkeypatch.setattr(uc, "send_update_notification_email", lambda: notified.append(True))

    uc.update_check()

    assert bool(notified) is expect_email
    assert holder.update_check_result_warning is expect_warning
    assert holder.update_check_result == rdata
