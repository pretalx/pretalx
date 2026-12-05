# Kiểm thử Hộp đen hợp nhất — V2-262 (`TableFilterSet.is_set`)

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_262_TableFilterSet_is_set.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Name / self.filters | P1: name không có trong self.filters → False; P2: name có trong self.filters → đánh giá has_value(value) and not is_default(value) | không có |
| Trạng thái table_filter & self.values[name] | P1: has_value=True, is_default=False → True; P2: has_value=True, is_default=True → False; P3: has_value=False → False | P4: thiếu khóa name trong self.values → KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-262-BB-01` | Phân hoạch | name/filters: P1 | self.filters = {}, self.values = {} | is_set("unknown") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-02` | Phân hoạch | name/filters: P2; trạng thái: P1 | filters={"state": f} (has_value=True, is_default=False), values={"state": "acc"} | is_set("state") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-03` | Phân hoạch | name/filters: P2; trạng thái: P2 | filters={"state": f} (has_value=True, is_default=True), values={"state": "all"} | is_set("state") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-04` | Phân hoạch | name/filters: P2; trạng thái: P3 | filters={"state": f} (has_value=False, is_default=False), values={"state": None} | is_set("state") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-05` | Phân hoạch | name/filters: P2; trạng thái: P4 | filters={"state": f}, values={} | is_set("state") | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
