from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.models import submission as submission_mod
from pretalx.submission.models.submission import SubmissionQuerySet


def test_V2_390_C2_L68_true_no_current_schedule():
    """Phủ nhánh L68->L69 (Đúng): event.current_schedule là None."""
    qs = SimpleNamespace(prefetch_related=MagicMock())
    event = SimpleNamespace(current_schedule=None)

    result = SubmissionQuerySet.with_current_slots(qs, event)

    assert result is qs
    qs.prefetch_related.assert_not_called()


def test_V2_390_C2_L68_false_has_current_schedule(monkeypatch):
    """Phủ nhánh L68->L70 (Sai): event.current_schedule tồn tại."""
    talks_qs = object()
    prefetch_obj = object()
    prefetch_cls = MagicMock(return_value=prefetch_obj)
    monkeypatch.setattr(submission_mod.models, "Prefetch", prefetch_cls)

    talks = SimpleNamespace(select_related=MagicMock(return_value=talks_qs))
    event = SimpleNamespace(current_schedule=SimpleNamespace(talks=talks))
    expected_qs = object()
    qs = SimpleNamespace(prefetch_related=MagicMock(return_value=expected_qs))

    result = SubmissionQuerySet.with_current_slots(qs, event)

    assert result is expected_qs
    talks.select_related.assert_called_once_with("room")
    prefetch_cls.assert_called_once_with(
        "slots", queryset=talks_qs, to_attr="_prefetched_current_slots"
    )
    qs.prefetch_related.assert_called_once_with(prefetch_obj)
