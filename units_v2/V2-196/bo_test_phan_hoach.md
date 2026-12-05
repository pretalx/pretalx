# V2-196 · `SubmissionInfoForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 198–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_196_SubmissionInfoForm_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.default_values``, ``commit``, ``self.cleaned_data``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.default_values``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `commit` | P1: `True`; P2: `False` | không có | không có biên số (kiểu bool) |
| `self.default_values` | P1: dict rỗng `{}`; P2: dict có ≥ 1 cặp `(key, value)` | không có | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) |
| `self.cleaned_data` | P1: chứa khóa `"image"`; P2: không chứa khóa `"image"` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-196-BB-01 | commit: P1; default_values: P2; cleaned_data: P1 | stub `super().save`, `self.default_values={"title": "Talk"}`, `self.cleaned_data={"image": "img.png"}` | `form.save(commit=True)` | Gán `instance.title = "Talk"`, gọi `super().save(commit=True)`, gọi `instance.process_image("image")`, trả về kết quả từ `super().save` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-02 | commit: P1; default_values: P1; cleaned_data: P2 | stub `super().save`, `self.default_values={}`, `self.cleaned_data={"title": "X"}` | `form.save(commit=True)` | Không gán thêm thuộc tính nào, gọi `super().save(commit=True)`, không gọi `process_image`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-03 | commit: P2; default_values: P2; cleaned_data: P1 | stub `super().save`, `self.default_values={"duration": 30}`, `self.cleaned_data={"image": "img.png"}` | `form.save(commit=False)` | Gán `instance.duration = 30`, gọi `super().save(commit=False)`, KHÔNG gọi `process_image`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-04 | commit: P2; default_values: P1; cleaned_data: P2 | stub `super().save`, `self.default_values={}`, `self.cleaned_data={}` | `form.save(commit=False, extra="k")` | Truyền `commit=False, extra="k"` cho `super().save`, không gọi `process_image`, trả về `result` | Đúng như kết quả mong đợi | Pass |
