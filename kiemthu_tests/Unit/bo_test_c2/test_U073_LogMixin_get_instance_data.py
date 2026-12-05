# U073 (LogMixin.get_instance_data) — Bộ test Hộp trắng (C2)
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


def test_get_instance_data_handles_exclusions_fk_file_uuid_and_scalar_fields():
    uid = uuid.UUID("12345678-1234-5678-1234-567812345678")

    class _FakeFK(models.ForeignKey):
        def __init__(self, name, attname):
            self.name = name
            self.attname = attname

    class _FakeFileField(models.FileField):
        def __init__(self, name):
            self.name = name

    class _FakeUUIDField(models.UUIDField):
        def __init__(self, name):
            self.name = name

    fields = [
        SimpleNamespace(name="created"),
        SimpleNamespace(name="password"),
        SimpleNamespace(name="avatar_thumbnail"),
        SimpleNamespace(name="auto_ts", auto_now=True),
        SimpleNamespace(name="auto_add_ts", auto_now_add=True),
        _FakeFK("submission", "submission_id"),
        _FakeFileField("attachment"),
        _FakeFileField("empty_file"),
        _FakeUUIDField("uid"),
        _FakeUUIDField("empty_uid"),
        SimpleNamespace(name="title"),
    ]
    obj = _DummyLogModel()
    obj._meta = SimpleNamespace(fields=fields)
    obj.submission_id = 42
    obj.attachment = SimpleNamespace(name="uploads/test.pdf")
    obj.empty_file = None
    obj.uid = uid
    obj.empty_uid = None
    obj.title = "Keynote"

    assert obj.get_instance_data() == {
        "submission": 42,
        "attachment": "uploads/test.pdf",
        "empty_file": None,
        "uid": str(uid),
        "empty_uid": None,
        "title": "Keynote",
    }
