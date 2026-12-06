# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-056` (`EventPluginSignal.send`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/signals.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_056_EventPluginSignal_send.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số receiver đang hoạt động | Số lượng phần tử (bước nhảy 1) | 1 receiver | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng gửi (sender), Danh sách receiver đã kết nối (self.receivers), Bộ nhớ đệm receiver (sender_receivers_cache), Bộ nhớ đệm ứng dụng (app_cache), Trạng thái hoạt động receiver (_is_active).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng gửi (sender) | P1: thực thể Event; P2: None | P3: đối tượng không phải Event → ValueError |
| Danh sách receiver đã kết nối (self.receivers) | P1: có receiver; P2: rỗng → trả về [] | — |
| Bộ nhớ đệm receiver (sender_receivers_cache) | P1: bình thường; P2: NO_RECEIVERS → trả về [] | — |
| Bộ nhớ đệm ứng dụng (app_cache) | P1: đã có dữ liệu; P2: rỗng → gọi _populate_app_cache() | — |
| Trạng thái hoạt động receiver (_is_active) | P1: True → gọi và thu kết quả; P2: False → bỏ qua | — |
| Số receiver đang hoạt động | P1: 0 receiver; P2: 1 receiver; P3: ≥ 2 receiver | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-056-BB-01` | Phân hoạch | sender: P2; self.receivers: P1; app_cache: P2; _is_active: P2 | app_cache rỗng; chỉ 1 receiver plugin 'pretalx_pages.signals.r2' | signal.send(sender=None) | _populate_app_cache được gọi 1 lần trước khi duyệt receiver; r2 không được gọi; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-02` | Phân hoạch | sender: P3 | signal có receiver | signal.send(sender='abc') | ValueError 'Sender needs to be an event.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-03` | Phân hoạch | self.receivers: P2 | signal mới không có receiver | signal.send(sender=event) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-04` | Biên | Số receiver đang hoạt động = 0 | 1 receiver plugin X, event.plugin_list=[] | signal.send(sender=event) | Trả về []; receiver không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-05` | Cận biên | sender: P1; self.receivers: P1; app_cache: P1; _is_active: P1; Số receiver đang hoạt động = 1 | app_cache đã có; receiver core 'pretalx.common.r1' trả 'a' | signal.send(sender=event, foo=1) | Trả về [(r1,'a')]; r1 được gọi với signal=signal, sender=event, foo=1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-056-BB-06` | Cận biên | Số receiver đang hoạt động = 2 | receiver 'pretalx.common.z.recv' và 'pretalx.common.a.recv' (đều thuộc CORE_MODULES) | signal.send(sender=event) | Kết quả 2 phần tử sắp theo (module, tên): 'pretalx.common.a' trước 'pretalx.common.z' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_056_EventPluginSignal_send.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_056_EventPluginSignal_send.py
"""V2-056 (EventPluginSignal.send) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): _is_active từng receiver
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sender, self.receivers / cache, app_cache
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace as NS
import pytest
from pretalx.common import signals
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _recv(module, name="recv", result=None, calls=None):
    def func(**kwargs):
        if calls is not None:
            calls.append(kwargs)
        return result

    func.__module__ = module
    func.__name__ = name
    return func

@pytest.fixture
def pages_cache(monkeypatch):
    monkeypatch.setitem(signals.app_cache, "pretalx_pages", NS(name="pretalx_pages"))

def _event(plugins=""):
    return Event(pk=999, slug="ev", plugins=plugins)

def test_V2_056_BB_01(monkeypatch, mocker):
    monkeypatch.setattr(signals, "app_cache", {})
    populate = mocker.patch.object(signals, "_populate_app_cache")
    calls = []
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx_pages.signals.r2", "r2", calls=calls), weak=False)
    assert sig.send(sender=None) == []
    populate.assert_called_once()
    assert calls == []

def test_V2_056_BB_02():
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx.common.x"), weak=False)
    with pytest.raises(ValueError, match="Sender needs to be an event."):
        sig.send(sender="abc")

def test_V2_056_BB_03():
    assert EventPluginSignal().send(sender=_event()) == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_056_BB_04(pages_cache):
    calls = []
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx_pages.signals", calls=calls), weak=False)
    assert sig.send(sender=_event("")) == []
    assert calls == []

def test_V2_056_BB_05(pages_cache):
    calls = []
    r1 = _recv("pretalx.common", "r1", result="a", calls=calls)
    sig = EventPluginSignal()
    sig.connect(r1, weak=False)
    ev = _event()
    assert sig.send(sender=ev, foo=1) == [(r1, "a")]
    assert calls == [{"signal": sig, "sender": ev, "foo": 1}]

def test_V2_056_BB_06(pages_cache):
    # module "core" dùng tiền tố pretalx.common.* để thuộc CORE_MODULES
    rz, ra = _recv("pretalx.common.z"), _recv("pretalx.common.a")
    sig = EventPluginSignal()
    sig.connect(rz, weak=False)
    sig.connect(ra, weak=False)
    result = sig.send(sender=_event())
    assert [r[0] for r in result] == [ra, rz]
```
