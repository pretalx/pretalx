from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import SubmissionValuesMixin


def test_v2_317_bb_01_regular_columns_only(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, {"title", "state"})

    assert result == []
    slot_pf_mock.assert_not_called()


def test_v2_317_bb_02_tags_and_resources_columns(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, {"tags", "resources"})

    assert result == ["tags", "resources"]
    slot_pf_mock.assert_not_called()


def test_v2_317_bb_03_slot_column_with_event(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"room"})

    assert result == [sentinel]
    slot_pf_mock.assert_called_once_with(event)


def test_v2_317_bb_04_tags_and_slot_column_with_event(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"tags", "start_time"})

    assert result == ["tags", sentinel]
    slot_pf_mock.assert_called_once_with(event)


def test_v2_317_bb_05_slot_column_without_event(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=None)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"room", "end"})

    assert result == []
    slot_pf_mock.assert_not_called()
