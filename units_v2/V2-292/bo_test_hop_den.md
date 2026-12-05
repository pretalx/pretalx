# Bộ kiểm thử Hộp đen hợp nhất — V2-292 (`BaseEventExtraLinkFormSet.get_queryset`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._queryset (trạng thái cache trên self)`, `self.role`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._queryset (trạng thái cache trên self)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chưa có thuộc tính _queryset → truy vấn super().get_queryset().filter(role=self.role) và lưu cache; P2: đã có thuộc tính _queryset → trả về trực tiếp cache, không gọi super().get_queryset() | không có | không có biên số – chỉ phân hoạch |
| `self.role` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: giá trị vai trò hợp lệ (ví dụ 'header', 'footer') → truyền vào filter(role=self.role) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-292-BB-01` | Phân hoạch | self._queryset: P1; self.role: P1 | obj chưa có _queryset, obj.role = 'header'; stub BaseInlineFormSet.get_queryset trả về base_qs | obj.get_queryset() | Gọi base_qs.filter(role='header'), gán kết quả vào obj._queryset và trả về kết quả đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-292-BB-02` | Phân hoạch | self._queryset: P2; self.role: P1 | obj đã có obj._queryset = cached_qs, obj.role = 'footer'; stub BaseInlineFormSet.get_queryset theo dõi số lần gọi | obj.get_queryset() | Trả về đúng cached_qs; không gọi BaseInlineFormSet.get_queryset | Đúng như kết quả mong đợi | **Pass** |
