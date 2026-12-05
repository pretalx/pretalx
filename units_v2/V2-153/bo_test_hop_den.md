# Bộ kiểm thử Hộp đen hợp nhất — V2-153 (`CachedFile.build_absolute_url`)

- **File nguồn:** `src/pretalx/common/models/file.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_153_CachedFile_build_absolute_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `file_field`, `request`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `file_field` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: truthy và có thuộc tính .url hợp lệ; P2: falsy (None, '') → trả về None; P3: truthy nhưng truy cập .url phát sinh AttributeError hoặc ValueError → trả về None | Không có | không có biên số – chỉ phân hoạch |
| `request` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng HTTP request có build_absolute_uri(url) → trả về URL tuyệt đối; P2: None → trả về None | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-153-BB-01` | Phân hoạch | file_field: P1; request: P1 | file_field.url = '/media/test.pdf', request có build_absolute_uri | CachedFile.build_absolute_url(file_field, request) | 'https://example.com/media/test.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-02` | Phân hoạch | file_field: P2 (None); request: P1 | request hợp lệ | CachedFile.build_absolute_url(None, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-03` | Phân hoạch | file_field: P2 (''); request: P1 | request hợp lệ | CachedFile.build_absolute_url('', request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-04` | Phân hoạch | file_field: P3 (AttributeError); request: P1 | file_field = object() không có .url | CachedFile.build_absolute_url(file_field, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-05` | Phân hoạch | file_field: P3 (ValueError); request: P1 | file_field.url ném ValueError | CachedFile.build_absolute_url(file_field, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-06` | Phân hoạch | file_field: P1; request: P2 (None) | file_field.url = '/media/test.pdf' | CachedFile.build_absolute_url(file_field, None) | None | Đúng như kết quả mong đợi | **Pass** |
