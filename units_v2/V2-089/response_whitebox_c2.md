# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-089` (`TalkUpdate.patch`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 385–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_089_TalkUpdate_patch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-089-WB-01 | `START → 1 → 2 → 4 → 7 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) |
| P2 | V2-089-WB-02 | `START → 1 → 8 → 9 → EXIT` | L388→L407 (Sai) |
| P3 | V2-089-WB-03 | `START → 1 → 2 → 3 → EXIT` | L388→L389 (Đúng); L391→L392 (Đúng) |
| P4 | V2-089-WB-04 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) |
| P5 | V2-089-WB-05 | `START → 1 → 2 → 4 → 5 → 7 → 9 → EXIT` | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-089-WB-01 | P1 | `test_talk_update_patch_moves_submission_without_touching_description` | talk = SimpleNamespace(pk=3, room=SimpleNamespace(pk=2), submission=SimpleNamespace(pk=99…; room = SimpleNamespace(pk=5); view, event = _make_talk_update_view(talk, room=room) (+6 thiết lập) | assert response.status_code == 200; assert json.loads(response.content) == {'id': 3} | L388→L389 (Đúng); L391→L393 (Sai); L400→L405 (Sai) | Pass |
| V2-089-WB-02 | P2 | `test_talk_update_patch_unschedules_when_start_missing` | talk = SimpleNamespace(pk=4, schedule=SimpleNamespace(pk=10)); view, event = _make_talk_update_view(talk); rf = RequestFactory() (+6 thiết lập) | assert response.status_code == 200; assert unscheduled == [talk] | L388→L407 (Sai) | Pass |
| V2-089-WB-03 | P3 | `test_talk_update_patch_returns_400_when_room_missing` | talk = SimpleNamespace(pk=1, room=SimpleNamespace(pk=2)); view, event = _make_talk_update_view(talk, room=None); rf = RequestFactory() (+5 thiết lập) | assert response.status_code == 400; assert json.loads(response.content) == {'error': 'Room unavailable.'} | L388→L389 (Đúng); L391→L392 (Đúng) | Pass |
| V2-089-WB-04 | P4 | `test_talk_update_patch_moves_break_updates_nonempty_description` | saved = []; talk = SimpleNamespace(pk=1, room=SimpleNamespace(pk=2), submission=None, description='Ol…; room = SimpleNamespace(pk=2) (+8 thiết lập) | assert response.status_code == 200; assert len(moved) == 1; assert str(talk.description) == 'Lunch' (+2 assert) | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L403 (Đúng) | Pass |
| V2-089-WB-05 | P5 | `test_talk_update_patch_moves_break_skips_empty_description` | saved = []; talk = SimpleNamespace(pk=2, room=SimpleNamespace(pk=2), submission=None, description='Ke…; room = SimpleNamespace(pk=2) (+7 thiết lập) | assert response.status_code == 200; assert talk.description == 'Keep'; assert saved == [] | L388→L389 (Đúng); L391→L393 (Sai); L400→L401 (Đúng); L402→L405 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_089_TalkUpdate_patch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_089_TalkUpdate_patch.py
# U144 (TalkUpdate.patch) — Bộ test Hộp trắng (C2)
import datetime as dt
import json
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.orga.views import schedule as schedule_views
from pretalx.orga.views.schedule import (
    RoomHide,
    ScheduleAvailabilities,
    TalkList,
    TalkUpdate,
    serialize_slot,
)


pytestmark = pytest.mark.unit

class _DummyRoomQuery:
    def __init__(self, rooms=None, first_room=None):
        self._rooms = rooms if rooms is not None else []
        self._first_room = first_room
        self.filter_kwargs = None
        self.prefetch_args = None

    def visible(self):
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._first_room

    def prefetch_related(self, *args):
        self.prefetch_args = args
        return self._rooms

def _make_talk_update_view(talk, room=None):
    view = TalkUpdate()
    view.kwargs = {"pk": talk.pk}
    request_event = SimpleNamespace(
        slug="conf",
        rooms=_DummyRoomQuery(first_room=room),
        cfp=SimpleNamespace(request_availabilities=True),
    )
    return view, request_event


def test_talk_update_patch_returns_400_when_room_missing():
    talk = SimpleNamespace(pk=1, room=SimpleNamespace(pk=2))
    view, event = _make_talk_update_view(talk, room=None)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/1/",
        data=json.dumps({"start": "2025-05-01T10:00:00+00:00"}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    response = view.patch(request, event="conf", pk=1)

    assert response.status_code == 400
    assert json.loads(response.content) == {"error": "Room unavailable."}


def test_talk_update_patch_moves_break_updates_nonempty_description(monkeypatch):
    saved = []
    talk = SimpleNamespace(
        pk=1,
        room=SimpleNamespace(pk=2),
        submission=None,
        description="Old",
        schedule=SimpleNamespace(pk=10),
        save=lambda **kwargs: saved.append(kwargs),
    )
    room = SimpleNamespace(pk=2)
    view, event = _make_talk_update_view(talk, room=room)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/1/",
        data=json.dumps(
            {
                "start": "2025-05-01T10:00:00+00:00",
                "end": "2025-05-01T10:30:00+00:00",
                "duration": "30",
                "title": "Lunch",
            }
        ),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    moved = []
    monkeypatch.setattr(
        schedule_views,
        "move_slot",
        lambda *args, **kwargs: moved.append((args, kwargs)),
    )
    monkeypatch.setattr(
        schedule_views, "get_talk_warnings", lambda *args, **kwargs: ["w1"]
    )
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views,
        "serialize_slot",
        lambda t, warnings=None: {"id": t.pk, "warnings": warnings},
    )

    response = view.patch(request, event="conf", pk=1)

    assert response.status_code == 200
    assert len(moved) == 1
    assert str(talk.description) == "Lunch"
    assert saved == [{"update_fields": ["description", "updated"]}]
    assert json.loads(response.content) == {"id": 1, "warnings": ["w1"]}


def test_talk_update_patch_moves_break_skips_empty_description(monkeypatch):
    saved = []
    talk = SimpleNamespace(
        pk=2,
        room=SimpleNamespace(pk=2),
        submission=None,
        description="Keep",
        schedule=SimpleNamespace(pk=10),
        save=lambda **kwargs: saved.append(kwargs),
    )
    room = SimpleNamespace(pk=2)
    view, event = _make_talk_update_view(talk, room=room)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/2/",
        data=json.dumps({"start": "2025-05-01T10:00:00+00:00", "title": ""}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    monkeypatch.setattr(schedule_views, "move_slot", lambda *args, **kwargs: None)
    monkeypatch.setattr(schedule_views, "get_talk_warnings", lambda *a, **kw: [])
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_slot", lambda t, warnings=None: {"id": t.pk}
    )

    response = view.patch(request, event="conf", pk=2)

    assert response.status_code == 200
    assert talk.description == "Keep"
    assert saved == []


def test_talk_update_patch_moves_submission_without_touching_description(monkeypatch):
    talk = SimpleNamespace(
        pk=3,
        room=SimpleNamespace(pk=2),
        submission=SimpleNamespace(pk=99),
        schedule=SimpleNamespace(pk=10),
    )
    room = SimpleNamespace(pk=5)
    view, event = _make_talk_update_view(talk, room=room)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/3/",
        data=json.dumps({"start": "2025-05-01T11:00:00+00:00", "room": 5}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    monkeypatch.setattr(schedule_views, "move_slot", lambda *args, **kwargs: None)
    monkeypatch.setattr(schedule_views, "get_talk_warnings", lambda *a, **kw: [])
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_slot", lambda t, warnings=None: {"id": t.pk}
    )

    response = view.patch(request, event="conf", pk=3)

    assert response.status_code == 200
    assert json.loads(response.content) == {"id": 3}


def test_talk_update_patch_unschedules_when_start_missing(monkeypatch):
    talk = SimpleNamespace(pk=4, schedule=SimpleNamespace(pk=10))
    view, event = _make_talk_update_view(talk)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/4/",
        data=json.dumps({}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    unscheduled = []
    monkeypatch.setattr(
        schedule_views, "unschedule_slot", lambda t: unscheduled.append(t)
    )
    monkeypatch.setattr(schedule_views, "get_talk_warnings", lambda *a, **kw: [])
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_slot", lambda t, warnings=None: {"id": t.pk}
    )

    response = view.patch(request, event="conf", pk=4)

    assert response.status_code == 200
    assert unscheduled == [talk]
```
