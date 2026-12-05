# Kiểm thử Hộp đen hợp nhất — V2-265 (`PretalxTable.as_values`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_265_PretalxTable_as_values.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số dòng | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | 0, 1, nom=3 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Exclude_columns, Record.code.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Exclude_columns | P1: None; P2: tập tên cột | — |
| Record.code | P1: có; P2: None/'' -> dùng pk | — |
| Số dòng | P1: 0; P2: >=1 | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U138-BB-01` | Phân hoạch | exclude_columns: P1; record.code: P1; số dòng: P2 | 3 submission có code 'A1','A2','A3'; export_columns [title, state] | list(table.as_values()) | 4 phần tử: header ['ID','Title','State'] + 3 dòng theo thứ tự rows, cột đầu là code | Đúng như kết quả mong đợi | **Pass** |
| `U138-BB-02` | Phân hoạch | exclude_columns: P2; record.code: P2 | 1 record không có code, pk=9, title='T'; export_columns [title, state] | list(table.as_values(exclude_columns=['state'])) | [['ID','Title'], [9, 'T']] | Đúng như kết quả mong đợi | **Pass** |
| `U138-BB-03` | Biên | số dòng: P1 – 0 dòng | bảng rỗng, export_columns [title, state] | list(table.as_values()) | [['ID', 'Title', 'State']] (chỉ header) | Đúng như kết quả mong đợi | **Pass** |
| `U138-BB-04` | Cận biên | dòng: 1, code:P1 | 1 submission code='ABC', title='T' | list(as_values()) | [[header], ['ABC', 'T', <state>]] | Đúng như kết quả mong đợi | **Pass** |
