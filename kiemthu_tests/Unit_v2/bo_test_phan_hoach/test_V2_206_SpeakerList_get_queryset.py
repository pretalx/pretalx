"""V2-206 (SpeakerList.get_queryset) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.request.GET.get("q")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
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

    speakers_fn = MagicMock(return_value=base_qs)
    talks_fn = MagicMock(return_value="TALKS_QS")
    lower_fn = MagicMock(side_effect=lambda col: f"LOWER({col})")
    prefetch_cls = MagicMock(side_effect=lambda *a, **kw: ("PREFETCH", a, kw))

    monkeypatch.setattr(speaker_module, "speakers_for_event", speakers_fn)
    monkeypatch.setattr(speaker_module, "talks_for_event", talks_fn)
    monkeypatch.setattr(speaker_module, "Lower", lower_fn)
    monkeypatch.setattr(speaker_module, "Prefetch", prefetch_cls)
    return base_qs, ordered_qs, prefetched_qs, filtered_qs, speakers_fn, talks_fn


def test_V2_206_BB_01_no_query_returns_unfiltered(monkeypatch):
    base_qs, ordered_qs, prefetched_qs, _, speakers_fn, talks_fn = _patch_orm(
        monkeypatch
    )
    event = SimpleNamespace(slug="conf")
    view = SimpleNamespace(request=SimpleNamespace(event=event, GET={}))

    result = SpeakerList.get_queryset(view)

    assert result is prefetched_qs
    speakers_fn.assert_called_once_with(event)
    talks_fn.assert_called_once_with(event)
    base_qs.order_by.assert_called_once_with("LOWER(effective_name)")
    ordered_qs.prefetch_related.assert_called_once_with(
        (
            "PREFETCH",
            ("submissions",),
            {"queryset": "TALKS_QS", "to_attr": "visible_talks"},
        )
    )
    prefetched_qs.filter.assert_not_called()


def test_V2_206_BB_02_with_query_filters_by_effective_name(monkeypatch):
    _, _, prefetched_qs, filtered_qs, _, _ = _patch_orm(monkeypatch)
    event = SimpleNamespace(slug="conf")
    view = SimpleNamespace(request=SimpleNamespace(event=event, GET={"q": "alice"}))

    result = SpeakerList.get_queryset(view)

    assert result is filtered_qs
    prefetched_qs.filter.assert_called_once_with(effective_name__icontains="alice")
