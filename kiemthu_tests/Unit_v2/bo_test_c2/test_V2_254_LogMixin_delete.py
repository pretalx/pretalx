# U185 (LogMixin.delete) — Bộ test Hộp trắng (C2)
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


def test_delete_logs_on_parent_when_enabled():
    parent_calls = []
    parent = SimpleNamespace(
        log_action=lambda action, **kwargs: parent_calls.append((action, kwargs))
    )
    obj = _DummyLogModel(log_prefix="talk.resource", log_parent=parent)

    result = obj.delete("arg1", log_kwargs={"person": "bob"}, using="default")

    assert result == "deleted"
    assert obj.delete_calls == [(("arg1",), {"using": "default"})]
    assert parent_calls == [("talk.resource.delete", {"person": "bob"})]


@pytest.mark.parametrize(
    ("skip_log", "log_prefix", "log_parent"),
    (
        (True, "talk.resource", SimpleNamespace(log_action=lambda *a, **kw: None)),
        (False, "talk.resource", None),
        (False, "talk.resource", SimpleNamespace()),
        (False, None, SimpleNamespace(log_action=lambda *a, **kw: None)),
    ),
)
def test_delete_skips_parent_logging_when_disabled_or_unconfigured(
    skip_log, log_prefix, log_parent
):
    obj = _DummyLogModel(log_prefix=log_prefix, log_parent=log_parent)

    assert obj.delete(skip_log=skip_log) == "deleted"
