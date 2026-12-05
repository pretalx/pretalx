# U232 (drop_sensitive_keys) — Bộ test Hộp trắng (C2)
import uuid
from types import SimpleNamespace
import pytest
from django.db import models
from pretalx.common.models.mixins import LogMixin, drop_sensitive_keys


pytestmark = pytest.mark.unit

class _BaseDeleteModel:
    def __init__(self):
        self.delete_calls = []

    def delete(self, *args, **kwargs):
        self.delete_calls.append((args, kwargs))
        return "deleted"

class _DummyLogModel(LogMixin, _BaseDeleteModel):
    log_prefix = "dummy.item"

    def __init__(self, pk=1, adding=False, log_prefix="dummy.item", log_parent=None):
        super().__init__()
        self.pk = pk
        self._state = SimpleNamespace(adding=adding)
        self.log_prefix = log_prefix
        self.log_parent = log_parent
        self.event = SimpleNamespace(slug="conf")

    def _log_event_kwargs(self):
        return {"event": self.event}


def test_drop_sensitive_keys_recursively_strips_sensitive_dict_keys():
    payload = {
        "name": "Alice",
        "password": "secret",
        "nested": {
            "client_secret": "xyz",
            "api_key_v2": "123",
            "role": "speaker",
        },
        "tags": ["a", "b"],
    }

    assert drop_sensitive_keys(payload) == {
        "name": "Alice",
        "nested": {"role": "speaker"},
        "tags": ["a", "b"],
    }
