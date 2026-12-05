# Kiểm thử Hộp đen hợp nhất — V2-255 (`ColourColumn.render`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_255_ColourColumn_render.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value | P1: có thuộc tính .color (dùng value.color và str(value)); P2: không có thuộc tính .color (VD str, dùng record.color và value) | không có |
| Record | P1: đối tượng có thuộc tính .color | P2: đối tượng không có .color (khi value không có .color → AttributeError) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-255-BB-01` | Phân hoạch | value: P1; record: P1 | stub color_dot; value có .color="#ff0000" và __str__() -> "Python" | col.render(value, record) | Gọi color_dot(color="#ff0000", label="Python") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-255-BB-02` | Phân hoạch | value: P2; record: P1 | stub color_dot; value="Backend", record.color="#00ff00" | col.render("Backend", record) | Gọi color_dot(color="#00ff00", label="Backend") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-255-BB-03` | Phân hoạch | value: P2; record: P2 | stub color_dot; value="Backend", record=object() không có .color | col.render("Backend", object()) | Phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
