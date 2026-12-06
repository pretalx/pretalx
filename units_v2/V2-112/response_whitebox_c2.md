# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-112` (`Event.named_plugin_locales`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/models/event.py` (dòng 514–524)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_112_Event_named_plugin_locales.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-112-WB-01 | `START → 1 → 2 → 7 → EXIT` | L518→L524 (thoát vòng lặp) |
| P2 | V2-112-WB-02 | `START → 1 → 2 → 3 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 3 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 6 → 3 → 2 → 7 → EXIT` | L518→L519 (lặp); L518→L524 (thoát vòng lặp); L519→L518 (thoát vòng lặp); L519→L520 (lặp); L520→L521 (Đúng); L520→L523 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-112-WB-01 | P1 | `test_c2_outer_loop_zero_iterations` | ev = SimpleNamespace(named_locales=[]) | assert event_model.Event.named_plugin_locales.func(ev) == {} | L518→L524 (thoát vòng lặp) | Pass |
| V2-112-WB-02 | P2 | `test_c2_inner_loop_zero_and_both_isinstance_branches` | ev = SimpleNamespace(named_locales=[('custom', 'Custom Name')]); result = event_model.Event.named_plugin_locales.func(ev) | assert result == {'tlh': 'Klingon', 'custom': 'Custom Name', 'unknown-code': 'unknown-code'} | L518→L519 (lặp); L518→L524 (thoát vòng lặp); L519→L518 (thoát vòng lặp); L519→L520 (lặp); L520→L521 (Đúng); L520→L523 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_112_Event_named_plugin_locales.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_112_Event_named_plugin_locales.py
# V2-112 (Event.named_plugin_locales) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.models import event as event_model


pytestmark = pytest.mark.unit


def test_c2_outer_loop_zero_iterations(monkeypatch):
    # Phủ L518→L524 (thoát vòng ngoài 0 lần)
    ev = SimpleNamespace(named_locales=[])
    monkeypatch.setattr(event_model.register_locales, "send", lambda sender: [])
    assert event_model.Event.named_plugin_locales.func(ev) == {}


def test_c2_inner_loop_zero_and_both_isinstance_branches(monkeypatch):
    # Phủ L518→L519 (lặp nhiều lần), L519→L518 (thoát vòng trong 0 lần & sau lặp),
    # L519→L520 (lặp vòng trong), L520→L521 (Đúng: tuple), L520→L523 (Sai: str)
    ev = SimpleNamespace(named_locales=[("custom", "Custom Name")])
    monkeypatch.setattr(
        event_model.register_locales,
        "send",
        lambda sender: [
            (object(), []),
            (object(), [("tlh", "Klingon"), "custom", "unknown-code"]),
        ],
    )
    result = event_model.Event.named_plugin_locales.func(ev)
    assert result == {
        "tlh": "Klingon",
        "custom": "Custom Name",
        "unknown-code": "unknown-code",
    }
```
