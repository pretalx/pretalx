# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-112` (`Event.named_plugin_locales`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_112_Event_named_plugin_locales.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách receiver của tín hiệu register_locales | Số lượng phần tử (bước nhảy 1) | 2 receiver | 0 (biên, không thể < 0), 1, 2 (cận biên) |
| Danh sách ngôn ngữ của một receiver (locales) | Số lượng phần tử (bước nhảy 1) | 2 ngôn ngữ | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Phần tử ngôn ngữ trong locales, Ngôn ngữ đặt tên riêng của sự kiện (self.named_locales).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách receiver của tín hiệu register_locales | P1: rỗng []; P2: có receiver trả về danh sách rỗng; P3: có receiver trả về ngôn ngữ | — |
| Danh sách ngôn ngữ của một receiver (locales) | P1: rỗng []; P2: có ít nhất 1 phần tử | — |
| Phần tử ngôn ngữ trong locales | P1: cặp (mã và tên); P2: chuỗi mã có trong LANGUAGE_NAMES; P3: chuỗi mã được ghi đè trong self.named_locales; P4: chuỗi mã không có trong cả hai (dùng nguyên mã) | — |
| Ngôn ngữ đặt tên riêng của sự kiện (self.named_locales) | P1: rỗng []; P2: có ánh xạ ghi đè hoặc bổ sung | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-112-BB-01` | Phân hoạch | register_locales: P1 ([]); named_locales: P1 | register_locales.send trả về [] | Event.named_plugin_locales.func(ev) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-02` | Phân hoạch | register_locales: P2 (locales=[]) | 1 receiver trả về [] | Event.named_plugin_locales.func(ev) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-03` | Phân hoạch | locale: P1 (tuple) | 1 receiver trả về [('tlh', 'Klingon')] | Event.named_plugin_locales.func(ev) | Trả về {'tlh': 'Klingon'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-04` | Phân hoạch | locale: P2 (str trong LANGUAGE_NAMES) | named_locales=[], receiver trả về ['en'] | Event.named_plugin_locales.func(ev) | Trả về {'en': LANGUAGE_NAMES['en']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-05` | Phân hoạch | locale: P3 (str ghi đè bởi named_locales) | named_locales=[('en', 'Custom English')], receiver trả về ['en'] | Event.named_plugin_locales.func(ev) | Trả về {'en': 'Custom English'} và không thay đổi LANGUAGE_NAMES gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BB-06` | Phân hoạch | locale: P4 (str không xác định) | named_locales=[], receiver trả về ['xx-unknown'] | Event.named_plugin_locales.func(ev) | Trả về {'xx-unknown': 'xx-unknown'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-01` | Biên | len(receivers) = 0 | register_locales.send trả về [] | Event.named_plugin_locales.func(ev) | Vòng ngoài 0 lần; trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-02` | Cận biên | len(receivers) = 1, len(locales) = 0 | [(r1, [])] | Event.named_plugin_locales.func(ev) | Vòng ngoài 1 lần, vòng trong 0 lần; trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-03` | Cận biên | len(receivers) = 1, len(locales) = 1 | [(r1, [('tlh', 'Klingon')])] | Event.named_plugin_locales.func(ev) | Trả về {'tlh': 'Klingon'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-04` | Cận biên | len(receivers) = 2, mỗi receiver có 2 phần tử | [(r1, [('a', 'A'), 'zz']), (r2, [('b', 'B'), 'yy'])] | Event.named_plugin_locales.func(ev) | Trả về {'a': 'A', 'zz': 'zz', 'b': 'B', 'yy': 'yy'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-112-BVA-05` | Cận biên | len(receivers) = 1, len(locales) = 2 | [(r1, [('a', 'A'), 'zz'])] | Event.named_plugin_locales.func(ev) | Trả về {'a': 'A', 'zz': 'zz'} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_112_Event_named_plugin_locales.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_112_Event_named_plugin_locales.py
"""V2-112 (Event.named_plugin_locales) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): danh sách receiver của register_locales, danh sách ngôn ngữ của một receiver (locales)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): phần tử ngôn ngữ trong locales, self.named_locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.event.models import event as event_model

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _run(monkeypatch, responses, named_locales=()):
    ev = SimpleNamespace(named_locales=named_locales)
    monkeypatch.setattr(
        event_model.register_locales,
        "send",
        lambda sender: responses if sender is ev else [],
    )
    return event_model.Event.named_plugin_locales.func(ev)

def test_V2_112_BB_01_no_receivers(monkeypatch):
    assert _run(monkeypatch, []) == {}

def test_V2_112_BB_02_receiver_with_empty_locales(monkeypatch):
    assert _run(monkeypatch, [(object(), [])]) == {}

def test_V2_112_BB_03_tuple_locale(monkeypatch):
    assert _run(monkeypatch, [(object(), [("tlh", "Klingon")])]) == {"tlh": "Klingon"}

def test_V2_112_BB_04_string_locale_from_language_names(monkeypatch):
    result = _run(monkeypatch, [(object(), ["en"])])
    assert result == {"en": event_model.LANGUAGE_NAMES["en"]}

def test_V2_112_BB_05_string_locale_overridden_by_named_locales(monkeypatch):
    original_en = event_model.LANGUAGE_NAMES["en"]
    result = _run(
        monkeypatch,
        [(object(), ["en"])],
        named_locales=[("en", "Custom English")],
    )
    assert result == {"en": "Custom English"}
    assert event_model.LANGUAGE_NAMES["en"] == original_en

def test_V2_112_BB_06_unknown_string_locale_falls_back_to_code(monkeypatch):
    assert _run(monkeypatch, [(object(), ["xx-unknown"])]) == {
        "xx-unknown": "xx-unknown"
    }

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_bva(monkeypatch, responses):
    ev = SimpleNamespace(named_locales=[])
    monkeypatch.setattr(event_model.register_locales, "send", lambda sender: responses)
    return event_model.Event.named_plugin_locales.func(ev)

def test_V2_112_BVA_01_zero_receivers(monkeypatch):
    assert _run_bva(monkeypatch, []) == {}

def test_V2_112_BVA_02_one_receiver_zero_locales(monkeypatch):
    assert _run_bva(monkeypatch, [(object(), [])]) == {}

def test_V2_112_BVA_03_one_receiver_one_locale(monkeypatch):
    assert _run_bva(monkeypatch, [(object(), [("tlh", "Klingon")])]) == {"tlh": "Klingon"}

def test_V2_112_BVA_04_two_receivers_two_locales_each(monkeypatch):
    result = _run_bva(
        monkeypatch,
        [
            (object(), [("a", "A"), "zz"]),
            (object(), [("b", "B"), "yy"]),
        ],
    )
    assert result == {"a": "A", "zz": "zz", "b": "B", "yy": "yy"}

def test_V2_112_BVA_05_one_receiver_two_locales(monkeypatch):
    result = _run_bva(monkeypatch, [(object(), [("a", "A"), "zz"])])
    assert result == {"a": "A", "zz": "zz"}
```
