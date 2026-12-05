# Bộ kiểm thử Hộp đen hợp nhất — V2-230 (`SubmissionsEditView.formset`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_230_SubmissionsEditView_formset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._resources_enabled`, `self.request.method`, `self.object`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._resources_enabled` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False (→ None); P2: True (→ tạo formset) | không có | không có biên số (kiểu bool) |
| `self.request.method` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "POST" (truyền request.POST, request.FILES); P2: khác "POST" (VD "GET", truyền None, files=None) | không có | không có biên số – chỉ phân hoạch |
| `self.object` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng submission khác None (dùng submission.resources.select_related("submission__event")); P2: None (dùng Resource.objects.none()) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-230-BB-01` | Phân hoạch | _resources_enabled: P1 | stub inlineformset_factory; self._resources_enabled = False | view.formset | Trả về None, không gọi inlineformset_factory | Đúng như kết quả mong đợi | **Pass** |
| `V2-230-BB-02` | Phân hoạch | _resources_enabled: P2; method: P1; object: P1 | stub inlineformset_factory, self.object có .resources.select_related(...), request.method="POST" | view.formset | Gọi formset_class(request.POST, files=request.FILES, queryset=qs, prefix="resource") và trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-230-BB-03` | Phân hoạch | _resources_enabled: P2; method: P2; object: P2 | stub inlineformset_factory, Resource.objects.none(), self.object=None, request.method="GET" | view.formset | Gọi formset_class(None, files=None, queryset=empty_qs, prefix="resource") và trả về instance | Đúng như kết quả mong đợi | **Pass** |
