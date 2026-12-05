# U032 (LogMixin.log_action) — Bộ test Hộp trắng (C2)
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
