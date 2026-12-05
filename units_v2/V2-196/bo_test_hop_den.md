# Bộ kiểm thử Hộp đen hợp nhất — V2-196 (`SubmissionInfoForm.save`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_196_SubmissionInfoForm_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.default_values` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `commit`, `self.cleaned_data`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `commit` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | không có | Không có biên số – chỉ phân hoạch |
| `self.default_values` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dict rỗng {}; P2: dict có ≥ 1 cặp (key, value) | không có | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) |
| `self.cleaned_data` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chứa khóa "image"; P2: không chứa khóa "image" | không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-196-BB-01` | Phân hoạch | commit: P1; default_values: P2; cleaned_data: P1 | stub super().save, self.default_values={"title": "Talk"}, self.cleaned_data={"image": "img.png"} | form.save(commit=True) | Gán instance.title = "Talk", gọi super().save(commit=True), gọi instance.process_image("image"), trả về kết quả từ super().save | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-02` | Phân hoạch | commit: P1; default_values: P1; cleaned_data: P2 | stub super().save, self.default_values={}, self.cleaned_data={"title": "X"} | form.save(commit=True) | Không gán thêm thuộc tính nào, gọi super().save(commit=True), không gọi process_image, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-03` | Phân hoạch | commit: P2; default_values: P2; cleaned_data: P1 | stub super().save, self.default_values={"duration": 30}, self.cleaned_data={"image": "img.png"} | form.save(commit=False) | Gán instance.duration = 30, gọi super().save(commit=False), KHÔNG gọi process_image, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-04` | Phân hoạch | commit: P2; default_values: P1; cleaned_data: P2 | stub super().save, self.default_values={}, self.cleaned_data={} | form.save(commit=False, extra="k") | Truyền commit=False, extra="k" cho super().save, không gọi process_image, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-05` | Biên | len(self.default_values) == 0 (vòng lặp 0 lần) | stub super().save, self.default_values={}, self.cleaned_data={} | form.save() | Không gán thuộc tính nào lên instance, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-06` | Cận biên | len(self.default_values) == 1 (vòng lặp 1 lần) | stub super().save, self.default_values={"a": 1}, self.cleaned_data={} | form.save() | Gán instance.a = 1, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-07` | Cận biên | len(self.default_values) == 2 (vòng lặp 2 lần) | stub super().save, self.default_values={"a": 1, "b": 2}, self.cleaned_data={} | form.save() | Gán cả instance.a = 1 và instance.b = 2, trả về result | Đúng như kết quả mong đợi | **Pass** |
