# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-129` (`TalkView.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 110–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_129_TalkView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-129-WB-01 | `START → 1 → 2 → EXIT` | L116→L117 (Đúng) |
| P2 | V2-129-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L116→L118 (Sai); L123→L124 (Đúng) |
| P3 | V2-129-WB-03 | `START → 1 → 3 → 5 → EXIT` | L116→L118 (Sai); L123→L125 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-129-WB-01 | P1 | `test_V2_129_C2_branch_L116_true_no_perm` | view = TalkView(); view.submission = SimpleNamespace(sorted_speakers=['S1']); view.scheduling_information_visible = True (+4 thiết lập) | assert ctx == {'speakers': ['S1']}; view.get_slot_context.assert_not_called() | L116→L117 (Đúng) | Pass |
| V2-129-WB-02 | P2 | `test_V2_129_C2_branch_L116_false_L123_true` | view = TalkView(); view.submission = SimpleNamespace(sorted_speakers=['S1']); view.scheduling_information_visible = True (+4 thiết lập) | assert ctx['talk_slots'] == ['slot1']; assert ctx['slot_ctx'] == 123; view.get_slot_context.assert_called_once_with(['slot1']) | L116→L118 (Sai); L123→L124 (Đúng) | Pass |
| V2-129-WB-03 | P3 | `test_V2_129_C2_branch_L116_false_L123_false` | view = TalkView(); view.submission = SimpleNamespace(sorted_speakers=['S1']); view.scheduling_information_visible = False (+4 thiết lập) | assert ctx['talk_slots'] == ['slot2']; assert 'slot_ctx' not in ctx; view.get_slot_context.assert_not_called() | L116→L118 (Sai); L123→L125 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_129_TalkView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_129_TalkView_get_context_data.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views.talk import TalkMixin, TalkView


def _make_schedule(slots):
    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.order_by.return_value = slots
    talks = MagicMock()
    talks.filter.return_value = qs
    return SimpleNamespace(talks=talks)


def test_V2_129_C2_branch_L116_true_no_perm(monkeypatch):
    """Phủ nhánh L116->L117 (if not has_perm: Đúng)."""
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=["S1"])
    view.scheduling_information_visible = True
    schedule = _make_schedule(["slot1"])
    view.request = SimpleNamespace(
        event=SimpleNamespace(current_schedule=schedule, wip_schedule=None),
        user=SimpleNamespace(has_perm=MagicMock(return_value=False)),
    )
    view.get_slot_context = MagicMock(return_value={"k": "v"})

    ctx = view.get_context_data()
    assert ctx == {"speakers": ["S1"]}
    view.get_slot_context.assert_not_called()


def test_V2_129_C2_branch_L116_false_L123_true(monkeypatch):
    """Phủ nhánh L116->L118 (Sai) và L123->L124 (Đúng)."""
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=["S1"])
    view.scheduling_information_visible = True
    schedule = _make_schedule(["slot1"])
    view.request = SimpleNamespace(
        event=SimpleNamespace(current_schedule=schedule, wip_schedule=None),
        user=SimpleNamespace(has_perm=MagicMock(return_value=True)),
    )
    view.get_slot_context = MagicMock(return_value={"slot_ctx": 123})

    ctx = view.get_context_data()
    assert ctx["talk_slots"] == ["slot1"]
    assert ctx["slot_ctx"] == 123
    view.get_slot_context.assert_called_once_with(["slot1"])


def test_V2_129_C2_branch_L116_false_L123_false(monkeypatch):
    """Phủ nhánh L116->L118 (Sai) và L123->L125 (Sai)."""
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=["S1"])
    view.scheduling_information_visible = False
    wip = _make_schedule(["slot2"])
    view.request = SimpleNamespace(
        event=SimpleNamespace(current_schedule=None, wip_schedule=wip),
        user=SimpleNamespace(has_perm=MagicMock(return_value=True)),
    )
    view.get_slot_context = MagicMock(return_value={"slot_ctx": 123})

    ctx = view.get_context_data()
    assert ctx["talk_slots"] == ["slot2"]
    assert "slot_ctx" not in ctx
    view.get_slot_context.assert_not_called()
```
