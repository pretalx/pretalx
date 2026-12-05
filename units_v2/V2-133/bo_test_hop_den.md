# Bộ kiểm thử Hộp đen hợp nhất — V2-133 (`SubmissionSerializer.get_resources`)

- **File nguồn:** `src/pretalx/api/serializers/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_133_SubmissionSerializer_get_resources.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `resource.link (khóa sắp xếp)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số resource: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `context['public_resources']`, `resource.url`, `resource.is_public`, `expand 'resources'`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `context['public_resources']` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: thiếu (True); P2: True; P3: False | - | Không có biên số – chỉ phân hoạch |
| `resource.url` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: link có giá trị; P2: file upload (url build từ base) | P3: url rỗng/None (không link, không file) | Không có biên số – chỉ phân hoạch |
| `resource.is_public` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | - | Không có biên số – chỉ phân hoạch |
| `resource.link (khóa sắp xếp)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: link chuỗi; P2: link None/'' (sắp như '') | - | số resource: 0, 1, 2 |
| `expand 'resources'` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không; P2: có | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U113-BB-01` | Phân hoạch | context: P1; url: P1; public: P1; sort: P1; expand: P1 | r1 public link='https://b.org', r2 public link='https://a.org' | context={} | Trả về [r2.pk, r1.pk] (sắp theo link) | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-02` | Phân hoạch | context: P2; url: P2; public: P1; sort: P2; expand: P2 | r5 public là file upload (link=None, url build từ base); ?expand=resources | context={'public_resources': True} | Trả về list dict serialize của r5 (link None sắp như '', không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-03` | Phân hoạch | context: P3; url: P1; public: P2; sort: P1; expand: P1 | r3 private link='https://c.org' | context={'public_resources': False} | Trả về [r3.pk] | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-04` | Phân hoạch | url: P3 | r4 public, link='' và không file | context={} | r4 bị loại → [] | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-05` | Biên | số resource: 0 | Submission không resource | context={} | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U113-BB-06` | Cận biên | số resource: 1 | Submission có r1 public link='https://b.org' | context={} | Trả về [r1.pk] | Đúng như kết quả mong đợi | **Pass** |
