# Bộ kiểm thử Hộp đen hợp nhất — V2-145 (`JsonSubfieldMixin.save`)

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_145_JsonSubfieldMixin_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `super().save (lớp cha trong MRO)`, `kwargs["commit"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `super().save (lớp cha trong MRO)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: lớp cha có save → gọi super().save(*args, **kwargs) lấy instance; P2: lớp cha không có save → lấy self.instance | — | không có biên số |
| `kwargs["commit"]` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: không truyền (mặc định True) → gọi instance.save(); P2: commit=True → gọi instance.save(); P3: commit=False → không gọi instance.save() | — | kiểu bool – không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-145-BB-01` | Phân hoạch | super().save: P1 (có); commit: P1 (mặc định True) | Lớp con (JsonSubfieldMixin, BaseWithSave), BaseWithSave.save trả về inst | form.save("arg1", extra=1) | Gọi super().save("arg1", extra=1), gọi _apply_json_subfields(), gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-02` | Phân hoạch | super().save: P1 (có); commit: P3 (False) | Lớp con (JsonSubfieldMixin, BaseWithSave), BaseWithSave.save trả về inst | form.save(commit=False) | Gọi super().save(commit=False), gọi _apply_json_subfields(), không gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-03` | Phân hoạch | super().save: P2 (không có); commit: P2 (True) | Lớp con chỉ kế thừa JsonSubfieldMixin, có self.instance = inst | form.save(commit=True) | Không gọi super().save, gọi _apply_json_subfields(), gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
| `V2-145-BB-04` | Phân hoạch | super().save: P2 (không có); commit: P3 (False) | Lớp con chỉ kế thừa JsonSubfieldMixin, có self.instance = inst | form.save(commit=False) | Không gọi super().save, gọi _apply_json_subfields(), không gọi inst.save(), trả về inst | Đúng như kết quả mong đợi | **Pass** |
