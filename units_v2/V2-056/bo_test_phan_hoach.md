# U134 · `EventPluginSignal.send` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/signals.py` (dòng 60–89)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U134_EventPluginSignal_send.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `_is_active từng receiver`, `sender`, `self.receivers / cache`, `app_cache`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`_is_active từng receiver`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| sender | P1: Event; P2: None | P3: đối tượng không phải Event → ValueError | không có biên số – chỉ phân hoạch |
| self.receivers / cache | P1: có receiver | P2: không receiver hoặc cache NO_RECEIVERS → [] | không có biên số – chỉ phân hoạch |
| app_cache | P1: đã có; P2: rỗng → _populate_app_cache() | - | không có biên số – chỉ phân hoạch |
| _is_active từng receiver | P1: True → gọi và thu kết quả; P2: False → bỏ | - | số receiver hoạt động: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U134-BB-01 | sender: P2; self.receivers / cache: P1; app_cache: P2; _is_active từng receiver: P2 | app_cache rỗng; chỉ 1 receiver plugin 'pretalx_pages.signals.r2' | signal.send(sender=None) | _populate_app_cache được gọi 1 lần trước khi duyệt receiver; r2 không được gọi; trả về [] | Đúng như kết quả mong đợi | Pass |
| U134-BB-02 | sender: P3 | signal có receiver | signal.send(sender='abc') | ValueError 'Sender needs to be an event.' | Đúng như kết quả mong đợi | Pass |
| U134-BB-03 | self.receivers / cache: P2 | signal mới không có receiver | signal.send(sender=event) | Trả về [] | Đúng như kết quả mong đợi | Pass |
