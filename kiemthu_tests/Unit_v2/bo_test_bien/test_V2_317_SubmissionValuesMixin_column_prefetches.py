from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import SubmissionValuesMixin


def test_v2_317_bb_06_boundary_empty_columns(monkeypatch):
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, set())

    assert result == []
    slot_pf_mock.assert_not_called()


def test_v2_317_bb_07_boundary_one_slot_column(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"start"})

    assert result == [sentinel]
    slot_pf_mock.assert_called_once_with(event)


def test_v2_317_bb_08_boundary_two_slot_columns(monkeypatch):
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"start", "end_date"})

    assert result == [sentinel]
    slot_pf_mock.assert_called_once_with(event)
