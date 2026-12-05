# Bộ kiểm thử Hộp đen hợp nhất — V2-299 (`TrustedPlainMailTextPlaceholder.render_sample`)

- **File nguồn:** `src/pretalx/mail/domain/placeholders.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._sample`, `event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._sample` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: callable nhận event → gọi self._sample(event) và trả về kết quả; P2: giá trị không phải callable (ví dụ chuỗi tĩnh 'Sample text') → trả về trực tiếp self._sample | không có | không có biên số – chỉ phân hoạch |
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng Event hợp lệ → được truyền làm đối số cho self._sample(event) khi self._sample là callable | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-299-BB-01` | Phân hoạch | self._sample: P1; event: P1 | self._sample = lambda e: f'Event: {e.name}' | TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name='PyCon')) | Event: PyCon | Đúng như kết quả mong đợi | **Pass** |
| `V2-299-BB-02` | Phân hoạch | self._sample: P2; event: P1 | self._sample = 'Static sample' | TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name='PyCon')) | Static sample | Đúng như kết quả mong đợi | **Pass** |
