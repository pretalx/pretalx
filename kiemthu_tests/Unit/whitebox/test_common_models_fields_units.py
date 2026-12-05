from types import SimpleNamespace

import pytest
from django.contrib.contenttypes.fields import GenericForeignKeyDescriptor
from django.db import models

from pretalx.common.models.fields import StaleTolerantGenericForeignKeyDescriptor

pytestmark = pytest.mark.unit


def _make_descriptor():
    cached = []
    field = SimpleNamespace(set_cached_value=lambda instance, value: cached.append((instance, value)))
    descriptor = StaleTolerantGenericForeignKeyDescriptor(field)
    return descriptor, cached


def test_stale_tolerant_gfk_get_returns_super_when_instance_is_none(monkeypatch):
    descriptor, cached = _make_descriptor()
    seen = []

    def fake_super_get(self, instance, cls=None):
        seen.append((instance, cls))
        return "class-descriptor"

    monkeypatch.setattr(GenericForeignKeyDescriptor, "__get__", fake_super_get)

    result = descriptor.__get__(None, SimpleNamespace)

    assert result == "class-descriptor"
    assert seen == [(None, SimpleNamespace)]
    assert cached == []


def test_stale_tolerant_gfk_get_returns_none_when_model_is_gone(monkeypatch):
    descriptor, cached = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_ONE))
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: True)
    monkeypatch.setattr(
        GenericForeignKeyDescriptor,
        "__get__",
        lambda *args, **kwargs: pytest.fail("super().__get__ should not be called"),
    )

    result = descriptor.__get__(instance, SimpleNamespace)

    assert result is None
    assert cached == [(instance, None)]


def test_stale_tolerant_gfk_get_temporarily_downgrades_fetch_raise(monkeypatch):
    descriptor, _ = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_RAISE))
    observed_modes = []
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: False)

    def fake_super_get(self, inst, cls=None):
        observed_modes.append(inst._state.fetch_mode)
        return "resolved-object"

    monkeypatch.setattr(GenericForeignKeyDescriptor, "__get__", fake_super_get)

    result = descriptor.__get__(instance, SimpleNamespace)

    assert result == "resolved-object"
    assert observed_modes == [models.FETCH_ONE]
    assert instance._state.fetch_mode is models.FETCH_RAISE


def test_stale_tolerant_gfk_get_restores_fetch_raise_on_exception(monkeypatch):
    descriptor, _ = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_RAISE))
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: False)

    def fake_super_get(self, inst, cls=None):
        raise RuntimeError("boom")

    monkeypatch.setattr(GenericForeignKeyDescriptor, "__get__", fake_super_get)

    with pytest.raises(RuntimeError, match="boom"):
        descriptor.__get__(instance, SimpleNamespace)

    assert instance._state.fetch_mode is models.FETCH_RAISE


def test_stale_tolerant_gfk_get_delegates_directly_for_non_raise_fetch_mode(monkeypatch):
    descriptor, _ = _make_descriptor()
    instance = SimpleNamespace(_state=SimpleNamespace(fetch_mode=models.FETCH_ONE))
    monkeypatch.setattr(descriptor, "_model_is_gone", lambda inst: False)
    monkeypatch.setattr(
        GenericForeignKeyDescriptor,
        "__get__",
        lambda self, inst, cls=None: "direct-object",
    )

    assert descriptor.__get__(instance, SimpleNamespace) == "direct-object"
    assert instance._state.fetch_mode is models.FETCH_ONE
