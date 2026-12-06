# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-128` (`draw_schedule_list`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 14–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_128_draw_schedule_list.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-128-WB-01 | `START → 1 → 2 → 5 → EXIT` | L16→L38 (thoát vòng lặp) |
| P2 | V2-128-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → EXIT` | L16→L17 (lặp); L16→L38 (thoát vòng lặp); L21→L16 (Sai) |
| P3 | V2-128-WB-03 | `START → 1 → 2 → 3 → 2 → 5 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → EXIT` | L16→L17 (lặp); L16→L38 (thoát vòng lặp); L21→L16 (Sai); L21→L22 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-128-WB-01 | P1 | `test_V2_128_C2_loop_exit_empty_data` | Gọi `test_V2_128_C2_loop_exit_empty_data` | assert draw_schedule_list([]) == '' | L16→L38 (thoát vòng lặp) | Pass |
| V2-128-WB-02 | P2 | `test_V2_128_C2_loop_enter_and_empty_talk_list` | data = [{'start': dt.date(2025, 5, 1), 'rooms': [{'talks': []}]}] | assert draw_schedule_list(data) == '' | L16→L17 (lặp); L16→L38 (thoát vòng lặp); L21→L16 (Sai) | Pass |
| V2-128-WB-03 | P3 | `test_V2_128_C2_loop_enter_and_non_empty_talk_list_both_branches` | t1 = SimpleNamespace(start=dt.datetime(2025, 5, 1, 9, 0), room=SimpleNamespace(name='R1')…; t2 = SimpleNamespace(start=dt.datetime(2025, 5, 1, 10, 0), room=SimpleNamespace(name='R1'…; t3 = SimpleNamespace(start=dt.datet… | assert '2025-05-01' in result; assert '2025-05-02' not in result; assert 'Intro, Bob (en); in R1' in result (+2 assert) | L16→L17 (lặp); L16→L38 (thoát vòng lặp); L21→L16 (Sai); L21→L22 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_128_draw_schedule_list.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_128_draw_schedule_list.py
import datetime as dt
from types import SimpleNamespace

import pretalx.agenda.views.ascii as ascii_module
from pretalx.agenda.views.ascii import draw_schedule_list


def test_V2_128_C2_loop_exit_empty_data(monkeypatch):
    """Phủ nhánh L16->L38 (thoát vòng lặp ngay khi data rỗng)."""
    monkeypatch.setattr(ascii_module, "strip_control_characters", lambda s: str(s or ""))
    assert draw_schedule_list([]) == ""


def test_V2_128_C2_loop_enter_and_empty_talk_list(monkeypatch):
    """Phủ nhánh L16->L17 (lặp) và L21->L16 (if talk_list: Sai)."""
    monkeypatch.setattr(ascii_module, "strip_control_characters", lambda s: str(s or ""))
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": []}]}]
    assert draw_schedule_list(data) == ""


def test_V2_128_C2_loop_enter_and_non_empty_talk_list_both_branches(monkeypatch):
    """Phủ nhánh L16->L17 (lặp), L21->L22 (if talk_list: Đúng) với cả talk có/không có submission."""
    monkeypatch.setattr(ascii_module, "strip_control_characters", lambda s: str(s or ""))
    t1 = SimpleNamespace(
        start=dt.datetime(2025, 5, 1, 9, 0),
        room=SimpleNamespace(name="R1"),
        submission=SimpleNamespace(title="Intro", display_speaker_names="Bob", content_locale="en"),
        description="",
    )
    t2 = SimpleNamespace(
        start=dt.datetime(2025, 5, 1, 10, 0),
        room=SimpleNamespace(name="R1"),
        submission=SimpleNamespace(title="Panel", display_speaker_names="", content_locale="en"),
        description="",
    )
    t3 = SimpleNamespace(
        start=dt.datetime(2025, 5, 1, 11, 0),
        room=SimpleNamespace(name="Lobby"),
        submission=None,
        description="Break",
    )
    data = [
        {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [t3, t1, t2]}]},
        {"start": dt.date(2025, 5, 2), "rooms": []},
    ]
    result = draw_schedule_list(data)
    assert "2025-05-01" in result
    assert "2025-05-02" not in result
    assert "Intro, Bob (en); in R1" in result
    assert "Panel, No speakers (en); in R1" in result
    assert "Break in Lobby" in result
```
