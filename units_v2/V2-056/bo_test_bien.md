# U134 · `EventPluginSignal.send` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/signals.py` (dòng 60–89)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U134_EventPluginSignal_send.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `_is_active từng receiver`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `sender`, `self.receivers / cache`, `app_cache`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `_is_active từng receiver` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số receiver hoạt động: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `sender` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `self.receivers / cache` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `app_cache` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U134-BB-04 | Biên | _is_active từng receiver: số receiver hoạt động 0 | 1 receiver plugin X, event.plugin_list=[] | signal.send(sender=event) | Trả về []; receiver không được gọi | Đúng như kết quả mong đợi | Pass |
| U134-BB-05 | Cận biên | sender: P1; self.receivers / cache: P1; app_cache: P1; _is_active từng receiver: P1 / số receiver hoạt động 1 | app_cache đã có; receiver core 'pretalx.common.r1' trả 'a' | signal.send(sender=event, foo=1) | Trả về [(r1,'a')]; r1 được gọi với signal=signal, sender=event, foo=1 | Đúng như kết quả mong đợi | Pass |
| U134-BB-06 | Cận biên | _is_active từng receiver: số receiver hoạt động 2 | receiver 'pretalx.common.z.recv' và 'pretalx.common.a.recv' (đều thuộc CORE_MODULES) | signal.send(sender=event) | Kết quả 2 phần tử sắp theo (module, tên): 'pretalx.common.a' trước 'pretalx.common.z' | Đúng như kết quả mong đợi | Pass |
