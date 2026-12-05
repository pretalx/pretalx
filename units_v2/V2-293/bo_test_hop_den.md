# Bộ kiểm thử Hộp đen hợp nhất — V2-293 (`BaseEventExtraLinkFormSet.save_new`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `commit`, `self.role`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `commit` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `self.role` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: role hợp lệ của formset (vd 'footer'/'header') | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U350-BB-01` | Phân hoạch | commit: P1; self.role: P1 | formset role='footer', form hợp lệ (label='Imprint', url='https://x.org') | save_new(form, commit=True) | Trả về instance có role='footer', pk khác None (đã lưu DB) | Đúng như kết quả mong đợi | **Pass** |
| `U350-BB-02` | Phân hoạch | commit: P2; self.role: P1 | như trên | save_new(form, commit=False) | Trả về instance có role='footer', pk is None; DB không thêm bản ghi | Đúng như kết quả mong đợi | **Pass** |
