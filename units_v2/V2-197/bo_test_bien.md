# V2-197 · `CfP.copy_data_from` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 145–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_197_CfP_copy_data_from.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-197-BB-06 | Biên | `len(skip_attributes) = 0` (min, bỏ qua 0 thuộc tính) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=[])` | Sao chép đủ 6 thuộc tính, gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-07 | Cận biên | `len(skip_attributes) = 1` (min+1, bỏ qua 1 thuộc tính) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline"])` | Giữ nguyên `headline`, sao chép 5 thuộc tính còn lại, gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-08 | Cận biên | `len(skip_attributes) = 5` (max-1, còn 1 thuộc tính để lặp) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline", "text", "opening", "deadline", "settings"])` | Chỉ sao chép `fields`, 5 thuộc tính còn lại giữ nguyên, gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
| V2-197-BB-09 | Biên | `len(skip_attributes) = 6` (max, 0 thuộc tính để lặp) | `self` và `other_cfp` có 6 thuộc tính khác nhau | `CfP.copy_data_from(self, other_cfp, skip_attributes=["headline", "text", "opening", "deadline", "settings", "fields"])` | Không sao chép thuộc tính nào, vẫn gọi `self.save()` | Đúng như kết quả mong đợi | Pass |
