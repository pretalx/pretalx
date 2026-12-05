# Kiểm thử Hộp đen hợp nhất — V2-145 (`JsonSubfieldMixin.save`)

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_145_JsonSubfieldMixin_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Super().save (lớp cha trong MRO) | P1: lớp cha có save → gọi super().save(*args, **kwargs) lấy instance; P2: lớp cha không có save → lấy self.instance | — |
| Tham số bổ sung["commit"] | P1: không truyền (mặc định True) → gọi instance.save(); P2: commit=True → gọi instance.save(); P3: commit=False → không gọi instance.save() | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-145-BB-01` | Phân hoạch | super().save: P1 (có); commit: P1 (mặc định True) | Lớp con (JsonSubfieldMixin, BaseWithSave), BaseWithSave.save trả về inst | form.save("arg1", extra=1) | Gọi super().save("arg1", extra=1), gọi _apply_json_subfields(), gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-02` | Phân hoạch | super().save: P1 (có); commit: P3 (False) | Lớp con (JsonSubfieldMixin, BaseWithSave), BaseWithSave.save trả về inst | form.save(commit=False) | Gọi super().save(commit=False), gọi _apply_json_subfields(), không gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-03` | Phân hoạch | super().save: P2 (không có); commit: P2 (True) | Lớp con chỉ kế thừa JsonSubfieldMixin, có self.instance = inst | form.save(commit=True) | Không gọi super().save, gọi _apply_json_subfields(), gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-04` | Phân hoạch | super().save: P2 (không có); commit: P3 (False) | Lớp con chỉ kế thừa JsonSubfieldMixin, có self.instance = inst | form.save(commit=False) | Không gọi super().save, gọi _apply_json_subfields(), không gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
