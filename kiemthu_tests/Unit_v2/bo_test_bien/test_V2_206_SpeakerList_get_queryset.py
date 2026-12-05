"""V2-206 (SpeakerList.get_queryset) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.request.GET.get("q")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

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


def test_V2_206_BB_03_boundary_empty_query_no_filter(monkeypatch):
    prefetched_qs, _ = _patch_orm(monkeypatch)
    view = SimpleNamespace(
        request=SimpleNamespace(event=SimpleNamespace(), GET={"q": ""})
    )

    result = SpeakerList.get_queryset(view)

    assert result is prefetched_qs
    prefetched_qs.filter.assert_not_called()


def test_V2_206_BB_04_near_boundary_single_char_query_filters(monkeypatch):
    prefetched_qs, filtered_qs = _patch_orm(monkeypatch)
    view = SimpleNamespace(
        request=SimpleNamespace(event=SimpleNamespace(), GET={"q": "a"})
    )

    result = SpeakerList.get_queryset(view)

    assert result is filtered_qs
    prefetched_qs.filter.assert_called_once_with(effective_name__icontains="a")
