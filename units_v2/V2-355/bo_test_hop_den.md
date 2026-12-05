# Bộ kiểm thử Hộp đen hợp nhất — V2-355 (`Anonymise.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_355_Anonymise_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.next_unanonymised`, `**kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.next_unanonymised` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: falsy (None) → submit_buttons có 1 nút (save); P2: truthy (có submission tiếp theo) → submit_buttons có 2 nút (save, next) | không có | không có biên số – chỉ phân hoạch |
| `**kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng {}; P2: có cặp key-value chuyển tiếp sang super().get_context_data(**kwargs) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-355-BB-01` | Phân hoạch | self.next_unanonymised: P1; **kwargs: P1 | super().get_context_data được stub trả về {} | self.next_unanonymised=None, kwargs={} | context["submit_buttons"] có 1 phần tử: Button(name="action", value="save") | Đúng như kết quả mong đợi | **Pass** |
| `V2-355-BB-02` | Phân hoạch | self.next_unanonymised: P2; **kwargs: P2 | super().get_context_data được stub trả về dict(kwargs) | self.next_unanonymised=SimpleNamespace(pk=7), kwargs={"extra": "val"} | context["extra"] == "val", context["submit_buttons"] có 2 phần tử: save và next (color="secondary", label chứa "Save and go to next unanonymised") | Đúng như kết quả mong đợi | **Pass** |
