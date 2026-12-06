# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-167` (`apply_timezone_edit`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/event.py` (dòng 408–421)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_167_apply_timezone_edit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-167-WB-01 | `START → 1 → 3 → 4 → EXIT` | L413→L416 (Sai); L420→L421 (Đúng) |
| P2 | V2-167-WB-02 | `START → 1 → 3 → EXIT` | L413→L416 (Sai); L420→thoát hàm (Sai) |
| P3 | V2-167-WB-03 | `START → 1 → 2 → EXIT` | L413→L414 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-167-WB-01 | P1 | `test_c2_branch_delta_nonzero` | moved = []; slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 12, 0, 0, tzinfo=dt.UTC)); ev = _make_event(dt.UTC, first_slot=slot) (+2 thiết lập) | assert moved == [((ev, dt.timedelta(hours=1)), {'past': True})] | L413→L416 (Sai); L420→L421 (Đúng) | Pass |
| V2-167-WB-02 | P2 | `test_c2_branch_delta_zero` | moved = []; slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 12, 0, 0, tzinfo=dt.UTC)); ev = _make_event(dt.UTC, first_slot=slot) (+2 thiết lập) | assert moved == [] | L413→L416 (Sai); L420→thoát hàm (Sai) | Pass |
| V2-167-WB-03 | P3 | `test_c2_branch_no_first_slot` | moved = []; ev = _make_event(dt.UTC, first_slot=None); old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=1))) (+1 thiết lập) | assert moved == [] | L413→L414 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_167_apply_timezone_edit.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_167_apply_timezone_edit.py
# V2-167 (apply_timezone_edit) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.event.domain import event as event_domain

pytestmark = pytest.mark.unit


def _make_event(tz, first_slot=None):
    talks = SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: first_slot))
    return SimpleNamespace(tz=tz, wip_schedule=SimpleNamespace(talks=talks))


def test_c2_branch_no_first_slot(monkeypatch):
    # Phủ nhánh 1: L413->L414 (not first_slot Đúng)
    moved = []
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    ev = _make_event(dt.UTC, first_slot=None)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=1)))
    event_domain.apply_timezone_edit(ev, old_ev)
    assert moved == []


def test_c2_branch_delta_nonzero(monkeypatch):
    # Phủ nhánh 2: L413->L416 (Sai) và nhánh 3: L420->L421 (delta Đúng)
    moved = []
    monkeypatch.setattr(event_domain, "_make_naive", lambda d: d.replace(tzinfo=None))
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 12, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.timezone(dt.timedelta(hours=1)))
    event_domain.apply_timezone_edit(ev, old_ev)
    assert moved == [((ev, dt.timedelta(hours=1)), {"past": True})]


def test_c2_branch_delta_zero(monkeypatch):
    # Phủ nhánh 2: L413->L416 (Sai) và nhánh 4: L420->thoát hàm (delta Sai)
    moved = []
    monkeypatch.setattr(event_domain, "_make_naive", lambda d: d.replace(tzinfo=None))
    monkeypatch.setattr(event_domain, "_move_slots", lambda *a, **kw: moved.append((a, kw)))
    slot = SimpleNamespace(start=dt.datetime(2026, 6, 10, 12, 0, 0, tzinfo=dt.UTC))
    ev = _make_event(dt.UTC, first_slot=slot)
    old_ev = SimpleNamespace(tz=dt.UTC)
    event_domain.apply_timezone_edit(ev, old_ev)
    assert moved == []
```
