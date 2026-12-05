# Bộ kiểm thử Hộp đen hợp nhất — V2-160 (`filters_to_querydict`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_160_filters_to_querydict.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `filters` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử list: 0, 1, 2.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `filters` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None; P2: {} ; P3: dict giá trị scalar; P4: dict giá trị list/tuple | - | số phần tử list: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U207-BB-01` | Phân hoạch | filters: P1 | - | None | QueryDict rỗng, mutable (_mutable=True) | Đúng như kết quả mong đợi | **Pass** |
| `U207-BB-02` | Phân hoạch | filters: P2 | - | {} | QueryDict rỗng | Đúng như kết quả mong đợi | **Pass** |
| `U207-BB-03` | Phân hoạch | filters: P3 | - | {'q':'x','n':5} | q='x', n='5' | Đúng như kết quả mong đợi | **Pass** |
| `U207-BB-04` | Phân hoạch | filters: P4 | - | {'state':['a','b']} | getlist('state')=['a','b'] | Đúng như kết quả mong đợi | **Pass** |
| `U207-BB-05` | Biên | list: 0 | - | {'state':[]} | 'state' trong QueryDict với getlist=[] | Đúng như kết quả mong đợi | **Pass** |
| `U207-BB-06` | Cận biên | list: 1 | - | {'state':['a']} | getlist('state')=['a'] | Đúng như kết quả mong đợi | **Pass** |
| `U207-BB-07` | Cận biên | list: 2 (tuple) | - | {'state':(1,2)} | getlist('state')=['1','2'] | Đúng như kết quả mong đợi | **Pass** |
