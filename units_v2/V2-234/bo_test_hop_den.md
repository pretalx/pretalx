# Bộ kiểm thử Hộp đen hợp nhất — V2-234 (`NamespacedCache.get_many`)

- **File nguồn:** `src/pretalx/common/cache.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_234_NamespacedCache_get_many.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `keys` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `keys` / số phần tử trả về từ cache: 0 (biên), 1 (cận biên), 2 (nhiều phần tử).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `keys` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng []; P2: danh sách không rỗng có khóa tồn tại trong cache; P3: danh sách có khóa không tồn tại (cache miss hoàn toàn hoặc một phần) | không có | độ dài `keys` / số phần tử trả về từ cache: 0 (biên), 1 (cận biên), 2 (nhiều phần tử) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-234-BB-01` | Phân hoạch | keys: P1 | cache không có dữ liệu cho khóa rỗng | ns_cache.get_many([]) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BB-02` | Phân hoạch | keys: P2 | cache chứa ns:a -> '1', ns:b -> '2' | ns_cache.get_many(['a', 'b']) | Trả về {'a': '1', 'b': '2'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BB-03` | Phân hoạch | keys: P3 | cache chỉ chứa ns:a -> '1' (thiếu b) | ns_cache.get_many(['a', 'b']) | Trả về {'a': '1'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BB-04` | Phân hoạch | keys: P3 (miss toàn bộ) | cache không chứa khóa nào trong keys | ns_cache.get_many(['x', 'y']) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BVA-01` | Biên | len(keys) = 0 (vòng lặp 0 lần) | cache rỗng | ns_cache.get_many([]) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BVA-02` | Cận biên | len(keys) = 1 (vòng lặp 1 lần) | cache chứa ns:k1 -> 'v1' | ns_cache.get_many(['k1']) | {'k1': 'v1'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BVA-03` | Cận biên | len(keys) = 2 (vòng lặp 2 lần) | cache chứa ns:k1 -> 'v1', ns:k2 -> 'v2' | ns_cache.get_many(['k1', 'k2']) | {'k1': 'v1', 'k2': 'v2'} | Đúng như kết quả mong đợi | **Pass** |
