from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import SubmissionValuesMixin


def test_v2_317_c2_branch_true_appends_slot_prefetch(monkeypatch):
    """Phủ nhánh L127->L128 (True): self.event truthy và columns giao slot_columns khác rỗng."""
    sentinel = object()
    slot_pf_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    event = SimpleNamespace(slug="ev")
    mixin = SimpleNamespace(event=event)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"tags", "resources", "start_date"})

    assert result == ["tags", "resources", sentinel]
    slot_pf_mock.assert_called_once_with(event)


def test_v2_317_c2_branch_false_no_event(monkeypatch):
    """Phủ nhánh L127->L129 (False): self.event là None."""
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=None)

    result = SubmissionValuesMixin.column_prefetches(mixin, {"room", "tags"})

    assert result == ["tags"]
    slot_pf_mock.assert_not_called()


def test_v2_317_c2_branch_false_no_slot_columns(monkeypatch):
    """Phủ nhánh L127->L129 (False): self.event truthy nhưng không giao slot_columns."""
    slot_pf_mock = MagicMock()
    monkeypatch.setattr(submission_module, "current_slots_prefetch", slot_pf_mock)
    mixin = SimpleNamespace(event=SimpleNamespace(slug="ev"))

    result = SubmissionValuesMixin.column_prefetches(mixin, {"resources"})

    assert result == ["resources"]
    slot_pf_mock.assert_not_called()
