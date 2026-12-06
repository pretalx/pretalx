# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-057` (`EventPluginSignal.send_robust`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/signals.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_057_EventPluginSignal_send_robust.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số receiver đang hoạt động (get_live_receivers) | Số lượng phần tử (bước nhảy 1) | 1 receiver | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng gửi (sender), Danh sách receiver đã kết nối (self.receivers), Bộ nhớ đệm receiver (sender_receivers_cache), Bộ nhớ đệm ứng dụng (app_cache), Trạng thái hoạt động receiver (_is_active), Kết quả thực thi receiver.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng gửi (sender) | P1: thực thể Event; P2: None | P3: đối tượng khác không phải Event (vd "not-event") → ValueError |
| Danh sách receiver đã kết nối (self.receivers) | P1: có receiver; P2: rỗng → trả về [] | — |
| Bộ nhớ đệm receiver (sender_receivers_cache) | P1: bình thường; P2: NO_RECEIVERS → trả về [] | — |
| Bộ nhớ đệm ứng dụng (app_cache) | P1: rỗng → gọi _populate_app_cache(); P2: đã có dữ liệu → không gọi lại | — |
| Trạng thái hoạt động receiver (_is_active) | P1: True (gọi receiver); P2: False (bỏ qua) | — |
| Kết quả thực thi receiver | P1: trả về giá trị bình thường; P2: ném Exception (ghi nhận cặp (receiver, err)) | — |
| Số receiver đang hoạt động (get_live_receivers) | P1: 0 receiver; P2: 1 receiver; P3: ≥ 2 receiver | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-057-BB-01` | Phân hoạch | sender: P3 | — | sender="not-an-event" | Ném ValueError("Sender needs to be an event.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-02` | Phân hoạch | sender: P1; self.receivers: P2 | self.receivers=[] | sender=event | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-03` | Phân hoạch | sender: P1; self.receivers: P1; sender_receivers_cache: P2 | self.receivers=[r], cache[event] is NO_RECEIVERS | sender=event | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-04` | Phân hoạch | sender: P1; app_cache: P1; _is_active: P1+P2; kết quả receiver: P1+P2 | app_cache={}, 3 receiver: active OK (b_fn), active raise (a_fn), inactive (c_fn) | sender=event, x=1 | Gọi _populate_app_cache(), trả về [(a_fn, RuntimeError), (b_fn, "ok")] (sắp xếp theo module, tên; bỏ qua c_fn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-05` | Phân hoạch | sender: P2; app_cache: P2; _is_active: P1; kết quả receiver: P1 | app_cache={"k": "v"}, 1 receiver active | sender=None | Không gọi _populate_app_cache(), trả về [(r, "res")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-06` | Biên | get_live_receivers(sender) có 0 phần tử | receivers=[object()], app_cache={"a": 1} | sender=event | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-07` | Cận biên | get_live_receivers(sender) có 1 phần tử | 1 receiver active r1 | sender=event | Trả về [(r1, "v1")] (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-057-BB-08` | Cận biên | get_live_receivers(sender) có 2 phần tử | 2 receiver active r_b, r_a | sender=event | Trả về [(r_a, "va"), (r_b, "vb")] (vòng lặp 2 lần, đã sort) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_057_EventPluginSignal_send_robust.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_057_EventPluginSignal_send_robust.py
"""V2-057 (EventPluginSignal.send_robust) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `self.receivers` & `sender_receivers_cache`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sender, self.receivers & sender_receivers_cache, app_cache, Trạng thái receiver (_is_active & kết quả), Trạng thái receiver (`_is_active` & kết quả)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.dispatch.dispatcher import NO_RECEIVERS
from pretalx.common import signals as signals_module
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_event(pk=1):
    ev = Event.__new__(Event)
    ev.pk = pk
    return ev

def _make_signal(receivers, cache=None, live=(), active_set=None):
    return SimpleNamespace(
        receivers=receivers,
        sender_receivers_cache=cache if cache is not None else {},
        get_live_receivers=lambda sender: list(live),
        _is_active=lambda sender, r: (active_set is None or r in active_set),
    )

def test_V2_057_BB_01_invalid_sender_raises():
    sig = _make_signal(receivers=[])
    with pytest.raises(ValueError, match="Sender needs to be an event."):
        EventPluginSignal.send_robust(sig, sender="not-an-event")

def test_V2_057_BB_02_no_receivers_returns_empty():
    sig = _make_signal(receivers=[])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []

def test_V2_057_BB_03_cached_no_receivers_returns_empty():
    ev = _make_event()
    sig = _make_signal(receivers=[object()], cache={ev: NO_RECEIVERS})
    assert EventPluginSignal.send_robust(sig, sender=ev) == []

def test_V2_057_BB_04_active_ok_active_error_inactive_and_populate_cache(monkeypatch):
    populated = []
    monkeypatch.setattr(signals_module, "app_cache", {})
    monkeypatch.setattr(signals_module, "_populate_app_cache", lambda: populated.append(True))

    def b_fn(signal, sender, **named):
        return f"ok:{named['x']}"

    def a_fn(signal, sender, **named):
        raise RuntimeError("boom")

    def c_fn(signal, sender, **named):
        return "ignored"

    ev = _make_event()
    sig = _make_signal(
        receivers=[b_fn, a_fn, c_fn],
        live=[b_fn, a_fn, c_fn],
        active_set={a_fn, b_fn},
    )
    res = EventPluginSignal.send_robust(sig, sender=ev, x=1)
    assert populated == [True]
    assert len(res) == 2
    assert res[0][0] is a_fn and isinstance(res[0][1], RuntimeError)
    assert res[1] == (b_fn, "ok:1")

def test_V2_057_BB_05_sender_none_with_populated_cache(monkeypatch):
    populated = []
    monkeypatch.setattr(signals_module, "app_cache", {"mod": "app"})
    monkeypatch.setattr(signals_module, "_populate_app_cache", lambda: populated.append(True))

    def r_fn(signal, sender, **named):
        return "res"

    sig = _make_signal(receivers=[r_fn], live=[r_fn])
    res = EventPluginSignal.send_robust(sig, sender=None)
    assert populated == []
    assert res == [(r_fn, "res")]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_signal_bva(live):
    return SimpleNamespace(
        receivers=[object()],
        sender_receivers_cache={},
        get_live_receivers=lambda sender: list(live),
        _is_active=lambda sender, r: True,
    )

def test_V2_057_BB_06_live_receivers_0(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})
    sig = _make_signal_bva([])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []

def test_V2_057_BB_07_live_receivers_1(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})

    def r1(signal, sender, **named):
        return "v1"

    sig = _make_signal_bva([r1])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == [(r1, "v1")]

def test_V2_057_BB_08_live_receivers_2_sorted(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})

    def r_b(signal, sender, **named):
        return "vb"

    def r_a(signal, sender, **named):
        return "va"

    sig = _make_signal_bva([r_b, r_a])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == [
        (r_a, "va"),
        (r_b, "vb"),
    ]
```
