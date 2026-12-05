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


def test_drop_sensitive_keys_returns_non_dict_unchanged():
    assert drop_sensitive_keys(["password", "secret"]) == ["password", "secret"]
    assert drop_sensitive_keys(None) is None


@pytest.mark.parametrize(
    ("adding", "pk"),
    (
        (True, 1),
        (False, None),
        (False, "abc"),
    ),
)
def test_log_action_returns_early_when_unsaved_or_non_int_pk(monkeypatch, adding, pk):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs),
    )
    obj = _DummyLogModel(pk=pk, adding=adding)

    assert obj.log_action("dummy.create") is None
    assert created == []


def test_log_action_returns_early_for_relative_action_without_prefix(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs),
    )
    obj = _DummyLogModel(log_prefix=None)

    assert obj.log_action(".create") is None
    assert created == []


def test_log_action_returns_early_when_diff_has_no_changes_and_no_data(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs),
    )
    monkeypatch.setattr(
        "pretalx.common.log.compute_log_changes", lambda old, new: {}
    )
    obj = _DummyLogModel()

    assert obj.log_action(".update", old_data={"a": 1}, new_data={"a": 1}) is None
    assert created == []


def test_log_action_creates_log_with_changes_when_data_is_none(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    monkeypatch.setattr(
        "pretalx.common.log.compute_log_changes",
        lambda old, new: {"title": ["old", "new"]},
    )
    obj = _DummyLogModel()

    result = obj.log_action(
        ".update",
        person="alice",
        orga=True,
        old_data={"title": "old", "password": "a"},
        new_data={"title": "new", "password": "b"},
    )

    assert result == "log-entry"
    assert len(created) == 1
    assert created[0]["action_type"] == "dummy.item.update"
    assert created[0]["content_object"] is obj
    assert created[0]["data"] == {"changes": {"title": ["old", "new"]}}
    assert created[0]["is_orga_action"] is True


def test_log_action_merges_changes_into_existing_data_and_masks_sensitive_keys(
    monkeypatch,
):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    monkeypatch.setattr(
        "pretalx.common.log.compute_log_changes",
        lambda old, new: {"title": ["a", "b"]},
    )
    obj = _DummyLogModel()
    content = SimpleNamespace(pk=99)

    obj.log_action(
        "custom.action",
        data={"password": "raw", "empty_secret": "", "note": "ok"},
        content_object=content,
        old_data={"title": "a"},
        new_data={"title": "b"},
    )

    assert created[0]["action_type"] == "custom.action"
    assert created[0]["content_object"] is content
    assert created[0]["data"] == {
        "password": "********",
        "empty_secret": "",
        "note": "ok",
        "changes": {"title": ["a", "b"]},
    }


def test_log_action_with_empty_changes_and_truthy_data_skips_changes_key(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    monkeypatch.setattr("pretalx.common.log.compute_log_changes", lambda old, new: {})
    obj = _DummyLogModel()

    obj.log_action("custom.action", data={"note": "kept"}, old_data={"a": 1})

    assert created[0]["data"] == {"note": "kept"}


def test_log_action_without_data_or_diff_creates_log_with_none_data(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    obj = _DummyLogModel()

    result = obj.log_action("custom.action")

    assert result == "log-entry"
    assert created[0]["data"] is None


def test_log_action_raises_type_error_for_non_dict_data():
    obj = _DummyLogModel()

    with pytest.raises(TypeError, match="dictionary"):
        obj.log_action("custom.action", data=["not-a-dict"])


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
