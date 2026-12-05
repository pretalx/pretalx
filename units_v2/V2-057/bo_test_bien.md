# V2-057 · `EventPluginSignal.send_robust` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/signals.py` (dòng 91–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_057_EventPluginSignal_send_robust.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.receivers` & `sender_receivers_cache``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``sender``, ``app_cache``, `Trạng thái receiver (`_is_active` & kết quả)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.receivers` & `sender_receivers_cache`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng live receiver: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``sender`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``app_cache`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `Trạng thái receiver (`_is_active` & kết quả)` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-057-BB-06 | Biên | `get_live_receivers(sender)` có 0 phần tử (`[]`) | `receivers=[object()]`, `app_cache={"a": 1}` | `sender=event` | Trả về `[]` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-07 | Cận biên | `get_live_receivers(sender)` có 1 phần tử | 1 receiver active `r1` | `sender=event` | Trả về `[(r1, "v1")]` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-057-BB-08 | Cận biên | `get_live_receivers(sender)` có 2 phần tử | 2 receiver active `r_b`, `r_a` | `sender=event` | Trả về `[(r_a, "va"), (r_b, "vb")]` (vòng lặp 2 lần, đã sort) | Đúng như kết quả mong đợi | Pass |
