# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-013` (`TalkSlotViewSet.get_queryset`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/schedule.py` (dòng 312–379)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 32`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-013-WB-01 | `START → 1 → 2 → EXIT` | L313→L314 (Đúng) |
| P2 | V2-013-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 12 → 14 → 18 → 20 → 21 → 22 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 12 → 14 → 18 → 20 → 22 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) |
| P3 | V2-013-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 10 → 12 → 13 → 14 → 15 → 16 → 18 → 20 → 22 → EXIT` | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) |
| P4 | V2-013-WB-04 | `START → 1 → 3 → 5 → 6 → 11 → 12 → 13 → 14 → 15 → 17 → 18 → 19 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-013-WB-01 | P1 | `test_talk_slot_get_queryset_returns_default_without_event` | view, _, _, _, sentinel_qs = _make_talk_slot_view(monkeypatch, event=False) | assert view.get_queryset() is sentinel_qs | L313→L314 (Đúng) | Pass |
| V2-013-WB-02 | P2 | `test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule` | view, query, submission_query, current_schedule, _ = _make_talk_slot_view(monkeypatch, is…; result = view.get_queryset() | assert result is query; assert submission_query.only_args == ('code', 'duration', 'submission_type', 'event'); assert query.filter_kwargs == {'schedule': current_schedule} | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) | Pass |
| V2-013-WB-03 | P3 | `test_talk_slot_get_queryset_list_orga_expanded_with_active_filter` | view, query, submission_query, _, _ = _make_talk_slot_view(monkeypatch, is_orga=True, act…; result = view.get_queryset() | assert result is query; assert query.filter_kwargs == {'schedule__event': view.event}; assert submission_query.select_related_calls == [('event', 'submission_type', 'track')] (+2 assert) | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) | Pass |
| V2-013-WB-04 | P4 | `test_talk_slot_get_queryset_retrieve_expanded` | view, query, _, _, _ = _make_talk_slot_view(monkeypatch, is_orga=False, action='retrieve'…; result = view.get_queryset() | assert result is query; assert ('submission', 'submission__event', 'submission__submission_type', 'submission__track', 'schedule__eve…; assert ('submission__track',) in query.select_related_calls (+1 assert) | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py
# U050 (TalkSlotViewSet.get_queryset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from rest_framework.exceptions import ValidationError
from pretalx.api.views import schedule as schedule_views


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self):
        self.filter_kwargs = None
        self.only_args = None
        self.select_related_calls = []
        self.prefetch_related_calls = []

    def all(self):
        return self

    def only(self, *fields):
        self.only_args = fields
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

    def prefetch_related(self, *fields):
        self.prefetch_related_calls.append(fields)
        return self

def _make_talk_slot_view(
    monkeypatch,
    *,
    event=True,
    is_orga=False,
    action="list",
    expand="",
    query_params=None,
):
    orga_query = _DummyQuery()
    public_query = _DummyQuery()
    submission_query = _DummyQuery()
    sentinel_qs = SimpleNamespace(name="default-queryset")

    monkeypatch.setattr(schedule_views, "TalkSlot", SimpleNamespace(objects=orga_query))
    monkeypatch.setattr(schedule_views, "public_talk_slots", lambda ev: public_query)
    monkeypatch.setattr(
        schedule_views, "Submission", SimpleNamespace(objects=submission_query)
    )
    monkeypatch.setattr(
        schedule_views, "Prefetch", lambda lookup, queryset=None: ("Prefetch", lookup, queryset)
    )
    monkeypatch.setattr(
        schedule_views, "sorted_speakers_prefetch", lambda prefix="": f"speakers:{prefix}"
    )

    view = schedule_views.TalkSlotViewSet()
    view.queryset = sentinel_qs
    view.action = action
    current_schedule = SimpleNamespace(pk=10)
    event_obj = SimpleNamespace(current_schedule=current_schedule) if event else None
    monkeypatch.setattr(
        schedule_views.TalkSlotViewSet, "event", property(lambda self: event_obj)
    )
    monkeypatch.setattr(
        schedule_views.TalkSlotViewSet, "is_orga", property(lambda self: is_orga)
    )
    params = {"expand": expand} if expand else {}
    if query_params:
        params.update(query_params)
    view.request = SimpleNamespace(query_params=params)
    view.filterset_class = SimpleNamespace(get_fields=lambda: {"room": None})
    expanded_set = {f.strip() for f in expand.split(",") if f.strip()}
    monkeypatch.setattr(
        view,
        "check_expanded_fields",
        lambda *fields: [field for field in fields if field in expanded_set],
    )
    active_query = orga_query if is_orga else public_query
    return view, active_query, submission_query, current_schedule, sentinel_qs


def test_talk_slot_get_queryset_returns_default_without_event(monkeypatch):
    view, _, _, _, sentinel_qs = _make_talk_slot_view(monkeypatch, event=False)

    assert view.get_queryset() is sentinel_qs


def test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule(
    monkeypatch,
):
    view, query, submission_query, current_schedule, _ = _make_talk_slot_view(
        monkeypatch, is_orga=False, action="list", expand=""
    )

    result = view.get_queryset()

    assert result is query
    assert submission_query.only_args == ("code", "duration", "submission_type", "event")
    assert query.filter_kwargs == {"schedule": current_schedule}


def test_talk_slot_get_queryset_list_orga_expanded_with_active_filter(monkeypatch):
    view, query, submission_query, _, _ = _make_talk_slot_view(
        monkeypatch,
        is_orga=True,
        action="list",
        expand="submission.track,submission.submission_type",
        query_params={"room": "1"},
    )

    result = view.get_queryset()

    assert result is query
    assert query.filter_kwargs == {"schedule__event": view.event}
    assert submission_query.select_related_calls == [
        ("event", "submission_type", "track")
    ]
    assert ("speakers:submission__", "submission__tags", "submission__resources") in query.prefetch_related_calls
    assert ("submission__track", "submission__submission_type") in query.prefetch_related_calls


def test_talk_slot_get_queryset_retrieve_expanded(monkeypatch):
    view, query, _, _, _ = _make_talk_slot_view(
        monkeypatch,
        is_orga=False,
        action="retrieve",
        expand="submission.track",
    )

    result = view.get_queryset()

    assert result is query
    assert (
        "submission",
        "submission__event",
        "submission__submission_type",
        "submission__track",
        "schedule__event",
    ) in query.select_related_calls
    assert ("submission__track",) in query.select_related_calls
    assert query.filter_kwargs is None
```
