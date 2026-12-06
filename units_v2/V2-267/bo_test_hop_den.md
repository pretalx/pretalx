# Kiểm thử Hộp đen hợp nhất — V2-267 (`resolve_choices`)

- **File nguồn:** `src/pretalx/common/templatetags/history.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_267_resolve_choices.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử của giá trị danh sách (value) | Số lượng phần tử (bước nhảy 1) | 3 phần tử | 0 (biên dưới, không thể < 0), 1 (cận biên dưới, không có dấu phẩy), 2 (cận biên có dấu ", ") |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bảng ánh xạ lựa chọn (choices).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bảng ánh xạ lựa chọn (choices) | P1: Từ điển có khóa khớp với giá trị đầu vào; P2: Từ điển rỗng hoặc không có khóa khớp (giữ nguyên giá trị gốc) | không có |
| Giá trị cần chuyển đổi (value) | P1: Danh sách (list) hoặc bộ (tuple) các giá trị; P2: Giá trị đơn có trong bảng ánh xạ; P3: Giá trị đơn không có trong bảng ánh xạ (hoặc None) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-267-BB-01` | Phân hoạch | choices: P1; value: P1 (list) | choices={"a": "Alpha", "b": "Beta"} | resolve_choices(choices, ["a", "x", "b"]) | "Alpha, x, Beta" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-02` | Phân hoạch | choices: P1; value: P1 (tuple) | choices={1: "One", 2: "Two"} | resolve_choices(choices, (1, 2)) | "One, Two" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-03` | Phân hoạch | choices: P1; value: P2 | choices={"open": "Open"} | resolve_choices(choices, "open") | "Open" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-04` | Phân hoạch | choices: P2; value: P3 | choices={"open": "Open"} | resolve_choices(choices, "closed") | "closed" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-05` | Phân hoạch | choices: P2; value: P3 (None) | choices={} | resolve_choices(choices, None) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-06` | Biên | len(value) = 0 (biên dưới, không thể < 0) | choices={"a": "A"} | resolve_choices(choices, []) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-07` | Cận biên | len(value) = 1 (1 phần tử, không có dấu phẩy) | choices={"a": "A"} | resolve_choices(choices, ["a"]) | "A" | Đúng như kết quả mong đợi | **Pass** |
| `V2-267-BB-08` | Cận biên | len(value) = 2 (2 phần tử, có dấu ", ") | choices={"a": "A", "b": "B"} | resolve_choices(choices, ["a", "b"]) | "A, B" | Đúng như kết quả mong đợi | **Pass** |
