# V2-196 · `SubmissionInfoForm.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 198–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_196_SubmissionInfoForm_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.default_values``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``commit``, ``self.cleaned_data``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.default_values`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) | Xét biên mạnh (OFAT) |
| ``commit`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.cleaned_data`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-196-BB-05 | Biên | `len(self.default_values) == 0` (vòng lặp 0 lần) | stub `super().save`, `self.default_values={}`, `self.cleaned_data={}` | `form.save()` | Không gán thuộc tính nào lên `instance`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-06 | Cận biên | `len(self.default_values) == 1` (vòng lặp 1 lần) | stub `super().save`, `self.default_values={"a": 1}`, `self.cleaned_data={}` | `form.save()` | Gán `instance.a = 1`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-07 | Cận biên | `len(self.default_values) == 2` (vòng lặp 2 lần) | stub `super().save`, `self.default_values={"a": 1, "b": 2}`, `self.cleaned_data={}` | `form.save()` | Gán cả `instance.a = 1` và `instance.b = 2`, trả về `result` | Đúng như kết quả mong đợi | Pass |
