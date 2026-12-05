# V2-241 · `AvailabilitiesField.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 505–515)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_241_AvailabilitiesField___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event``, ``instance``, ``kwargs["initial"]``, ``kwargs["help_text"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: đối tượng truthy; P2: `None` | không có | không có biên số – kiểm tra truthy/None |
| `instance` | P1: đối tượng truthy; P2: `None` | không có | không có biên số – kiểm tra truthy/None |
| `kwargs["initial"]` | P1: không truyền (tự serialize nếu đủ `event` & `instance`); P2: có truyền sẵn (giữ nguyên) | không có | không có biên số – chỉ phân hoạch |
| `kwargs["help_text"]` | P1: không truyền (mặc định `default_help_text`); P2: truyền chuỗi tùy chỉnh (giữ nguyên) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-241-BB-01 | `event`: P1; `instance`: P1; `initial`: P1; `help_text`: P1 | `_serialize` trả về `'{"availabilities": []}'` | `AvailabilitiesField(event=ev, instance=inst, resolution="15m")` | Gọi `_serialize(ev, inst)` gán vào `initial`, `help_text == default_help_text`, `added_help_text == default_help_text`, lưu `event`/`instance`/`resolution` | Đúng như kết quả mong đợi | Pass |
| V2-241-BB-02 | `event`: P1; `instance`: P1; `initial`: P2; `help_text`: P2 | Truyền sẵn `initial="custom"`, `help_text="My help"` | `AvailabilitiesField(event=ev, instance=inst, initial="custom", help_text="My help")` | Không gọi `_serialize`, giữ `initial == "custom"` và `help_text == "My help"` | Đúng như kết quả mong đợi | Pass |
| V2-241-BB-03 | `event`: P2 (`None`); `instance`: P1; `initial`: P1 | `event=None` | `AvailabilitiesField(event=None, instance=inst)` | Không gọi `_serialize`, `initial` là `None` | Đúng như kết quả mong đợi | Pass |
| V2-241-BB-04 | `event`: P1; `instance`: P2 (`None`); `initial`: P1 | `instance=None` | `AvailabilitiesField(event=ev, instance=None)` | Không gọi `_serialize`, `initial` là `None` | Đúng như kết quả mong đợi | Pass |
