# V2-112 · `Event.named_plugin_locales` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/models/event.py` (dòng 514–524)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_112_Event_named_plugin_locales.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``register_locales.send(sender=self)``, `Phần tử `locale` trong `locales``, ``self.named_locales``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``register_locales.send(sender=self)``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `register_locales.send(sender=self)` | P1: không có receiver (`[]`); P2: receiver trả về `locales` rỗng; P3: receiver trả về `locales` không rỗng | — | số receiver: 0 (biên), 1, 2 (cận biên); số phần tử `locales`: 0 (biên), 1, 2 (cận biên) |
| Phần tử `locale` trong `locales` | P1: `tuple(code, name)`; P2: `str` có trong `LANGUAGE_NAMES`; P3: `str` có trong `self.named_locales`; P4: `str` không có trong cả hai (fallback) | — | không có biên |
| `self.named_locales` | P1: rỗng `[]`; P2: chứa ánh xạ ghi đè/bổ sung | — | không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-112-BB-01 | `register_locales`: P1 (`[]`); `named_locales`: P1 | `register_locales.send` trả về `[]` | `Event.named_plugin_locales.func(ev)` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BB-02 | `register_locales`: P2 (`locales=[]`) | 1 receiver trả về `[]` | `Event.named_plugin_locales.func(ev)` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BB-03 | `locale`: P1 (`tuple`) | 1 receiver trả về `[("tlh", "Klingon")]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"tlh": "Klingon"}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BB-04 | `locale`: P2 (`str` trong `LANGUAGE_NAMES`) | `named_locales=[]`, receiver trả về `["en"]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"en": LANGUAGE_NAMES["en"]}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BB-05 | `locale`: P3 (`str` ghi đè bởi `named_locales`) | `named_locales=[("en", "Custom English")]`, receiver trả về `["en"]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"en": "Custom English"}` và không làm thay đổi `LANGUAGE_NAMES` gốc | Đúng như kết quả mong đợi | Pass |
| V2-112-BB-06 | `locale`: P4 (`str` không xác định) | `named_locales=[]`, receiver trả về `["xx-unknown"]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"xx-unknown": "xx-unknown"}` | Đúng như kết quả mong đợi | Pass |
