# Kiểm thử Hộp đen hợp nhất — V2-265 (`PretalxTable.as_values`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_265_PretalxTable_as_values.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số dòng dữ liệu (self.rows) | Số lượng phần tử (bước nhảy 1) | 3 dòng | 0 (biên dưới, không thể < 0), 1 (cận biên dưới) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách cột loại trừ (exclude_columns), Mã bản ghi (record.code).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách cột loại trừ (exclude_columns) | P1: Không truyền (None) hoặc rỗng; P2: Tập tên cột cần loại trừ khỏi bảng xuất | không có |
| Mã bản ghi (record.code) | P1: Có mã code khác rỗng (dùng code làm ID); P2: Không có code hoặc rỗng (dùng pk làm ID) | không có |
| Số dòng dữ liệu (self.rows) | P1: 0 dòng (chỉ xuất dòng tiêu đề); P2: Từ 1 dòng trở lên | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-265-BB-01` | Phân hoạch | exclude_columns: P1; record.code: P1; số dòng: P2 | 3 submission có code 'A1','A2','A3'; export_columns [title, state] | list(table.as_values()) | 4 phần tử: header ['ID','Title','State'] + 3 dòng theo thứ tự rows, cột đầu là code | Đúng như kết quả mong đợi | **Pass** |
| `V2-265-BB-02` | Phân hoạch | exclude_columns: P2; record.code: P2 | 1 record không có code, pk=9, title='T'; export_columns [title, state] | list(table.as_values(exclude_columns=['state'])) | [['ID','Title'], [9, 'T']] | Đúng như kết quả mong đợi | **Pass** |
| `V2-265-BB-03` | Biên | số dòng = 0 (biên dưới, không thể < 0) | bảng rỗng, export_columns [title, state] | list(table.as_values()) | [['ID', 'Title', 'State']] (chỉ header) | Đúng như kết quả mong đợi | **Pass** |
| `V2-265-BB-04` | Cận biên | số dòng = 1 (cận biên dưới) | 1 submission code='ABC', title='T' | list(table.as_values()) | [[header], ['ABC', 'T', <state>]] | Đúng như kết quả mong đợi | **Pass** |
