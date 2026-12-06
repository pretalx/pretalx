# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-056` (`EventPluginSignal.send`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/signals.py` (dòng 60–89)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_056_EventPluginSignal_send.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-056-WB-01 | `START → 1 → 2 → EXIT` | L69→L70 (Đúng) |
| P2 | V2-056-WB-02 | `START → 1 → 3 → 4 → EXIT` | L69→L72 (Sai); L73→L77 (Đúng) |
| P3 | V2-056-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 7 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → 7 → 10 → EXIT` | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-056-WB-01 | P1 | `test_send_raises_value_error_for_non_event_sender` | sig = EventPluginSignal(); sig.send(sender=SimpleNamespace(slug='not-an-event')) | Ném ngoại lệ (pytest.raises(ValueError, match='Sender needs to be an event')) | L69→L70 (Đúng) | Pass |
| V2-056-WB-02 | P2 | `test_send_returns_empty_when_no_receivers_or_no_receivers_cached` | sig = EventPluginSignal(); event = Event(pk=1, slug='conf'); sig.receivers = [object()] (+1 thiết lập) | assert sig.send(sender=None) == []; assert sig.send(sender=event) == [] | L69→L72 (Sai); L73→L77 (Đúng) | Pass |
| V2-056-WB-03 | P3 | `test_send_populates_app_cache_filters_active_and_sorts_responses` | sig = EventPluginSignal(); sig.receivers = [object()]; event = Event(pk=1, slug='conf') (+6 thiết lập) | assert populated == [True]; assert result == [(r_a, 'a-res'), (r_b, 'b-res')] | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_056_EventPluginSignal_send.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_056_EventPluginSignal_send.py
# U134 (EventPluginSignal.send) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.dispatch.dispatcher import NO_RECEIVERS
from pretalx.common import signals as common_signals
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event


pytestmark = pytest.mark.unit

def _make_receiver(module_name, name, return_value=None):
    def _fn(signal, sender, **named):
        return return_value

    _fn.__module__ = module_name
    _fn.__name__ = name
    return _fn


def test_send_raises_value_error_for_non_event_sender():
    sig = EventPluginSignal()

    with pytest.raises(ValueError, match="Sender needs to be an event"):
        sig.send(sender=SimpleNamespace(slug="not-an-event"))


def test_send_returns_empty_when_no_receivers_or_no_receivers_cached():
    sig = EventPluginSignal()
    event = Event(pk=1, slug="conf")

    assert sig.send(sender=None) == []
    assert sig.send(sender=event) == []

    sig.receivers = [object()]
    sig.sender_receivers_cache[event] = NO_RECEIVERS
    assert sig.send(sender=event) == []


def test_send_populates_app_cache_filters_active_and_sorts_responses(monkeypatch):
    sig = EventPluginSignal()
    sig.receivers = [object()]
    event = Event(pk=1, slug="conf")
    populated = []

    def fake_populate():
        populated.append(True)
        common_signals.app_cache["fake"] = SimpleNamespace(name="fake")

    monkeypatch.setattr(common_signals, "app_cache", {})
    monkeypatch.setattr(common_signals, "_populate_app_cache", fake_populate)

    r_b = _make_receiver("pkg.b", "recv_b", return_value="b-res")
    r_a = _make_receiver("pkg.a", "recv_a", return_value="a-res")
    r_inactive = _make_receiver("pkg.c", "recv_c", return_value="c-res")

    monkeypatch.setattr(sig, "get_live_receivers", lambda sender: [r_b, r_inactive, r_a])
    monkeypatch.setattr(sig, "_is_active", lambda sender, recv: recv is not r_inactive)

    result = sig.send(sender=event, extra=123)

    assert populated == [True]
    assert result == [(r_a, "a-res"), (r_b, "b-res")]

    # Second send when app_cache is already populated does not repopulate
    sig.send(sender=event, extra=456)
    assert populated == [True]
```
