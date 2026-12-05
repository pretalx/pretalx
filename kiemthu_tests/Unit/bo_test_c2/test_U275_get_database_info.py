# U275 (get_database_info) — Bộ test Hộp trắng (C2)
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
