# Kiểm thử Hộp đen hợp nhất — V2-160 (`filters_to_querydict`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_160_filters_to_querydict.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử của giá trị danh sách trong filters | Số lượng phần tử (bước nhảy 1) | 2 phần tử | 0 (rỗng, không thể < 0), 1 (1 phần tử), 2 (2 phần tử) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ lọc đầu vào (filters) | P1: None → QueryDict rỗng sửa được; P2: từ điển rỗng {} → QueryDict rỗng; P3: từ điển có giá trị đơn (chuỗi hoặc số) → lưu chuỗi đơn; P4: từ điển có giá trị danh sách hoặc tuple → gọi setlist với từng phần tử dạng chuỗi | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-160-BB-01` | Phân hoạch | filters: P1 | - | None | QueryDict rỗng, mutable (_mutable=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-02` | Phân hoạch | filters: P2 | - | {} | QueryDict rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-03` | Phân hoạch | filters: P3 | - | {'q':'x','n':5} | q='x', n='5' | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-04` | Phân hoạch | filters: P4 | - | {'state':['a','b']} | getlist('state')=['a','b'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-05` | Biên | list: 0 | - | {'state':[]} | 'state' trong QueryDict với getlist=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-06` | Cận biên | list: 1 | - | {'state':['a']} | getlist('state')=['a'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-07` | Cận biên | list: 2 (tuple) | - | {'state':(1,2)} | getlist('state')=['1','2'] | Đúng như kết quả mong đợi | **Pass** |
