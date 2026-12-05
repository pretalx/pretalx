from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views import speaker as speaker_module
from pretalx.agenda.views.speaker import SpeakerList


def _patch_orm(monkeypatch):
    filtered_qs = MagicMock(name="filtered_qs")
    prefetched_qs = MagicMock(name="prefetched_qs")
    prefetched_qs.filter.return_value = filtered_qs
    ordered_qs = MagicMock(name="ordered_qs")
    ordered_qs.prefetch_related.return_value = prefetched_qs
    base_qs = MagicMock(name="base_qs")
    base_qs.order_by.return_value = ordered_qs

    monkeypatch.setattr(
        speaker_module, "speakers_for_event", MagicMock(return_value=base_qs)
    )
    monkeypatch.setattr(
        speaker_module, "talks_for_event", MagicMock(return_value="TALKS_QS")
    )
    monkeypatch.setattr(speaker_module, "Lower", MagicMock(return_value="LOWER"))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value="PREFETCH"))
    return prefetched_qs, filtered_qs


def test_c2_query_present_branch_true(monkeypatch):
    """Phủ nhánh L52->L53 (Đúng: có tham số q -> gọi filter)."""
    prefetched_qs, filtered_qs = _patch_orm(monkeypatch)
    view = SimpleNamespace(
        request=SimpleNamespace(event=SimpleNamespace(), GET={"q": "bob"})
    )
    assert SpeakerList.get_queryset(view) is filtered_qs
    prefetched_qs.filter.assert_called_once_with(effective_name__icontains="bob")


def test_c2_query_absent_branch_false(monkeypatch):
    """Phủ nhánh L52->L54 (Sai: không có q -> không gọi filter)."""
    prefetched_qs, _ = _patch_orm(monkeypatch)
    view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(), GET={}))
    assert SpeakerList.get_queryset(view) is prefetched_qs
    prefetched_qs.filter.assert_not_called()
