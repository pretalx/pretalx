# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-057` (`EventPluginSignal.send_robust`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/signals.py` (dòng 91–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_057_EventPluginSignal_send_robust.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-057-WB-01 | `START → 1 → 2 → EXIT` | L101→L102 (Đúng) |
| P2 | V2-057-WB-02 | `START → 1 → 3 → 4 → EXIT` | L101→L104 (Sai); L105→L109 (Đúng) |
| P3 | V2-057-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 12 → EXIT` | L101→L104 (Sai); L105→L111 (Sai); L111→L112 (Đúng); L114→L122 (thoát vòng lặp) |
| P4 | V2-057-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 12 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → 10 → 7 → 12 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → 11 → 7 → 12 → EXIT` | L101→L104 (Sai); L105→L111 (Sai); L111→L114 (Sai); L114→L115 (lặp); L114→L122 (thoát vòng lặp); L115→L114 (Sai); L115→L116 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-057-WB-01 | P1 | `test_c2_invalid_sender_raises` | sig = SimpleNamespace(receivers=[], sender_receivers_cache={}); EventPluginSignal.send_robust(sig, sender=123) | Ném ngoại lệ (pytest.raises(ValueError)) | L101→L102 (Đúng) | Pass |
| V2-057-WB-02 | P2 | `test_c2_no_receivers_early_return` | ev = _make_event(); sig = SimpleNamespace(receivers=[object()], sender_receivers_cache={ev: NO_RECEIVERS}) | assert EventPluginSignal.send_robust(sig, sender=ev) == [] | L101→L104 (Sai); L105→L109 (Đúng) | Pass |
| V2-057-WB-03 | P3 | `test_c2_empty_cache_and_zero_live_receivers` | called = []; sig = SimpleNamespace(receivers=[object()], sender_receivers_cache={}, get_live_receivers… | assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []; assert called == [1] | L101→L104 (Sai); L105→L111 (Sai); L111→L112 (Đúng); L114→L122 (thoát vòng lặp) | Pass |
| V2-057-WB-04 | P4 | `test_c2_populated_cache_and_active_inactive_error_receivers` | sig = SimpleNamespace(receivers=[ok_r, err_r, skip_r], sender_receivers_cache={}, get_liv…; res = EventPluginSignal.send_robust(sig, sender=_make_event()) | assert len(res) == 2; assert res[0][0] is err_r and isinstance(res[0][1], ZeroDivisionError); assert res[1] == (ok_r, 42) | L101→L104 (Sai); L105→L111 (Sai); L111→L114 (Sai); L114→L115 (lặp); L114→L122 (thoát vòng lặp); L115→L114 (Sai); L115→L116 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_057_EventPluginSignal_send_robust.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_057_EventPluginSignal_send_robust.py
# V2-057 (EventPluginSignal.send_robust) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.dispatch.dispatcher import NO_RECEIVERS
from pretalx.common import signals as signals_module
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

pytestmark = pytest.mark.unit


def _make_event(pk=1):
    ev = Event.__new__(Event)
    ev.pk = pk
    return ev


def test_c2_invalid_sender_raises():
    # L101->L102 (True)
    sig = SimpleNamespace(receivers=[], sender_receivers_cache={})
    with pytest.raises(ValueError):
        EventPluginSignal.send_robust(sig, sender=123)


def test_c2_no_receivers_early_return():
    # L101->L104 (False), L105->L109 (True)
    ev = _make_event()
    sig = SimpleNamespace(receivers=[object()], sender_receivers_cache={ev: NO_RECEIVERS})
    assert EventPluginSignal.send_robust(sig, sender=ev) == []


def test_c2_empty_cache_and_zero_live_receivers(monkeypatch):
    # L101->L104 (F), L105->L111 (F), L111->L112 (True), L114->L122 (0 iter)
    called = []
    monkeypatch.setattr(signals_module, "app_cache", {})
    monkeypatch.setattr(signals_module, "_populate_app_cache", lambda: called.append(1))
    sig = SimpleNamespace(
        receivers=[object()],
        sender_receivers_cache={},
        get_live_receivers=lambda s: [],
        _is_active=lambda s, r: True,
    )
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []
    assert called == [1]


def test_c2_populated_cache_and_active_inactive_error_receivers(monkeypatch):
    # L111->L114 (False), L114->L115 (loop), L115->L114 (False: inactive),
    # L115->L116 (True: active normal & active raising Exception), L114->L122 (exit)
    monkeypatch.setattr(signals_module, "app_cache", {"x": "y"})

    def ok_r(signal, sender, **named):
        return 42

    def err_r(signal, sender, **named):
        raise ZeroDivisionError("err")

    def skip_r(signal, sender, **named):
        return "skip"

    sig = SimpleNamespace(
        receivers=[ok_r, err_r, skip_r],
        sender_receivers_cache={},
        get_live_receivers=lambda s: [ok_r, err_r, skip_r],
        _is_active=lambda s, r: r is not skip_r,
    )
    res = EventPluginSignal.send_robust(sig, sender=_make_event())
    assert len(res) == 2
    assert res[0][0] is err_r and isinstance(res[0][1], ZeroDivisionError)
    assert res[1] == (ok_r, 42)
```
