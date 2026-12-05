# V2-197 · `CfP.copy_data_from` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 145–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_197_CfP_copy_data_from.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``skip_attributes``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``other_cfp``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``skip_attributes`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số thuộc tính bị bỏ qua: 0, 1, 5, 6 | Xét biên mạnh (OFAT) |
| ``other_cfp`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-197-BB-06 | Biên | `len(skip_attributes) = 0` (min, bỏ qua 0 thuộc tính) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=[])` | Sao chép đủ 6 thuộc tính, gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-07 | Cận biên | `len(skip_attributes) = 1` (min+1, bỏ qua 1 thuộc tính) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline"])` | Giữ nguyên `headline`, sao chép 5 thuộc tính còn lại, gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-08 | Cận biên | `len(skip_attributes) = 5` (max-1, còn 1 thuộc tính để lặp) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline", "text", "opening", "deadline", "settings"])` | Chỉ sao chép `fields`, 5 thuộc tính còn lại giữ nguyên, gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-09 | Biên | `len(skip_attributes) = 6` (max, 0 thuộc tính để lặp) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline", "text", "opening", "deadline", "settings", "fields"])` | Không sao chép thuộc tính nào, vẫn gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
