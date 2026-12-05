# V2-112 · `Event.named_plugin_locales` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/models/event.py` (dòng 514–524)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_112_Event_named_plugin_locales.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``register_locales.send(sender=self)``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Phần tử `locale` trong `locales``, ``self.named_locales``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``register_locales.send(sender=self)`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số receiver: 0 (biên), 1, 2 (cận biên); số phần tử `locales`: 0 (biên), 1, 2 (cận biên) | Xét biên mạnh (OFAT) |
| `Phần tử `locale` trong `locales`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.named_locales`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-112-BVA-01 | Biên | `len(receivers) = 0` | `register_locales.send` trả về `[]` | `Event.named_plugin_locales.func(ev)` | Vòng ngoài 0 lần; trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BVA-02 | Cận biên | `len(receivers) = 1`, `len(locales) = 0` | `[(r1, [])]` | `Event.named_plugin_locales.func(ev)` | Vòng ngoài 1 lần, vòng trong 0 lần; trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BVA-03 | Cận biên | `len(receivers) = 1`, `len(locales) = 1` | `[(r1, [("tlh", "Klingon")])]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"tlh": "Klingon"}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BVA-04 | Cận biên | `len(receivers) = 2`, mỗi receiver có `2` phần tử | `[(r1, [("a", "A"), "zz"]), (r2, [("b", "B"), "yy"])]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"a": "A", "zz": "zz", "b": "B", "yy": "yy"}` | Đúng như kết quả mong đợi | Pass |
