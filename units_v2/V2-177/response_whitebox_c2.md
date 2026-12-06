# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-177` (`DashboardEventListView.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 78–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_177_DashboardEventListView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-177-WB-01 | `START → 1 → 2 → 6 → EXIT` | L82→L87 (thoát vòng lặp) |
| P2 | V2-177-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT` | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng) |
| P3 | V2-177-WB-03 | `START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L86 (Sai) |
| P4 | V2-177-WB-04 | `START → 1 → 2 → 3 → 4 → 2 → 6 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng); L83→L86 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-177-WB-01 | P1 | `test_V2_177_C2_01_empty_queryset_zero_loop` | view, spk = _setup(monkeypatch, []); ctx = view.get_context_data() | assert ctx['current_orga_events'] == []; assert ctx['past_orga_events'] == []; assert ctx['speaker_events'] == ['s1'] (+1 assert) | L82→L87 (thoát vòng lặp) | Pass |
| V2-177-WB-02 | P2 | `test_V2_177_C2_02_current_event_true_branch` | e_cur = SimpleNamespace(date_to=date(2026, 6, 15)); view, _ = _setup(monkeypatch, [e_cur]); ctx = view.get_context_data() | assert ctx['current_orga_events'] == [e_cur]; assert ctx['past_orga_events'] == [] | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng) | Pass |
| V2-177-WB-03 | P3 | `test_V2_177_C2_03_past_event_false_branch` | e_past = SimpleNamespace(date_to=date(2026, 6, 14)); view, _ = _setup(monkeypatch, [e_past]); ctx = view.get_context_data() | assert ctx['current_orga_events'] == []; assert ctx['past_orga_events'] == [e_past] | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L86 (Sai) | Pass |
| V2-177-WB-04 | P4 | `test_V2_177_C2_04_two_events_both_branches` | e_cur = SimpleNamespace(date_to=date(2026, 6, 20)); e_past = SimpleNamespace(date_to=date(2026, 6, 1)); view, _ = _setup(monkeypatch, [e_cur, e_past]) (+1 thiết lập) | assert ctx['current_orga_events'] == [e_cur]; assert ctx['past_orga_events'] == [e_past] | L82→L83 (lặp); L82→L87 (thoát vòng lặp); L83→L84 (Đúng); L83→L86 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_177_DashboardEventListView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_177_DashboardEventListView_get_context_data.py
from datetime import date, datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import DashboardEventListView


def _setup(monkeypatch, events):
    fixed_now = datetime(2026, 6, 15, 0, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(dashboard, "now", lambda: fixed_now)
    spk = MagicMock(return_value=["s1"])
    monkeypatch.setattr(dashboard, "speaker_events_for_user", spk)
    view = DashboardEventListView()
    view.queryset = events
    view.__dict__["can_create_event"] = False
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    return view, spk


def test_V2_177_C2_01_empty_queryset_zero_loop(monkeypatch):
    """Phủ nhánh L82→L87 (thoát vòng lặp ngay, 0 lần lặp)."""
    view, spk = _setup(monkeypatch, [])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == []
    assert ctx["speaker_events"] == ["s1"]
    spk.assert_called_once_with(view.request.user)


def test_V2_177_C2_02_current_event_true_branch(monkeypatch):
    """Phủ nhánh L82→L83 (lặp 1 lần), L83→L84 (True), L82→L87 (thoát)."""
    e_cur = SimpleNamespace(date_to=date(2026, 6, 15))
    view, _ = _setup(monkeypatch, [e_cur])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [e_cur]
    assert ctx["past_orga_events"] == []


def test_V2_177_C2_03_past_event_false_branch(monkeypatch):
    """Phủ nhánh L82→L83 (lặp 1 lần), L83→L86 (False), L82→L87 (thoát)."""
    e_past = SimpleNamespace(date_to=date(2026, 6, 14))
    view, _ = _setup(monkeypatch, [e_past])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == [e_past]


def test_V2_177_C2_04_two_events_both_branches(monkeypatch):
    """Phủ vòng lặp 2 lần với cả nhánh True và False trong cùng lượt gọi."""
    e_cur = SimpleNamespace(date_to=date(2026, 6, 20))
    e_past = SimpleNamespace(date_to=date(2026, 6, 1))
    view, _ = _setup(monkeypatch, [e_cur, e_past])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [e_cur]
    assert ctx["past_orga_events"] == [e_past]
```
