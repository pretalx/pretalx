# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-205` (`ScheduleNoJsView.get_schedule_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 279–292)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_205_ScheduleNoJsView_get_schedule_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-205-WB-01 | `START → 1 → 2 → 4 → EXIT` | L287→L292 (thoát vòng lặp) |
| P2 | V2-205-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L287→L288 (lặp); L287→L292 (thoát vòng lặp) |
| P3 | V2-205-WB-03 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L287→L288 (lặp); L287→L292 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-205-WB-01 | P1 | `test_c2_loop_zero_iterations` | sched = SimpleNamespace(version='1.0'); view = SimpleNamespace(get_object=MagicMock(return_value=sched)) | assert ScheduleNoJsView.get_schedule_data(view) == {'data': []} | L287→L292 (thoát vòng lặp) | Pass |
| V2-205-WB-02 | P2 | `test_c2_loop_one_iteration` | sched = SimpleNamespace(version=None); t1 = _make_talk('t1', 10, 1, 1); view = SimpleNamespace(get_object=MagicMock(return_value=sched)) | assert ScheduleNoJsView.get_schedule_data(view) == {'data': [{'index': 1, 'talks': [t1]}]} | L287→L288 (lặp); L287→L292 (thoát vòng lặp) | Pass |
| V2-205-WB-03 | P3 | `test_c2_loop_two_iterations` | sched = SimpleNamespace(version='2.0'); t1 = _make_talk('t1', 10, None, 2); t2 = _make_talk('t2', 5, 0, 1) (+2 thiết lập) | assert ScheduleNoJsView.get_schedule_data(view) == {'data': [{'index': 1, 'talks': [t2, t1]}, {'index': 2, 't… | L287→L288 (lặp); L287→L292 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_205_ScheduleNoJsView_get_schedule_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_205_ScheduleNoJsView_get_schedule_data.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleNoJsView


def _make_talk(title, start, room_pos, room_id):
    return SimpleNamespace(
        title=title,
        start=start,
        room=SimpleNamespace(position=room_pos, id=room_id),
    )


def test_c2_loop_zero_iterations(monkeypatch):
    """Phủ nhánh L287->L292 (vòng lặp 0 lần)."""
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))
    assert ScheduleNoJsView.get_schedule_data(view) == {"data": []}


def test_c2_loop_one_iteration(monkeypatch):
    """Phủ nhánh L287->L288 (lặp 1 lần) -> L287->L292."""
    sched = SimpleNamespace(version=None)
    t1 = _make_talk("t1", 10, 1, 1)
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(
            return_value=SimpleNamespace(
                data=[{"index": 1, "rooms": [{"talks": [t1]}]}]
            )
        ),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))
    assert ScheduleNoJsView.get_schedule_data(view) == {
        "data": [{"index": 1, "talks": [t1]}]
    }


def test_c2_loop_two_iterations(monkeypatch):
    """Phủ nhánh L287->L288 (lặp 2 lần) -> L287->L292."""
    sched = SimpleNamespace(version="2.0")
    t1 = _make_talk("t1", 10, None, 2)
    t2 = _make_talk("t2", 5, 0, 1)
    raw = [
        {"index": 1, "rooms": [{"talks": [t1, t2]}]},
        {"index": 2, "rooms": []},
    ]
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=raw)),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))
    assert ScheduleNoJsView.get_schedule_data(view) == {
        "data": [
            {"index": 1, "talks": [t2, t1]},
            {"index": 2, "talks": []},
        ]
    }
```
