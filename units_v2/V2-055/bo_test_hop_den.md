# Bộ kiểm thử Hộp đen hợp nhất — V2-055 (`FileCleanupMixin.save`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_055_FileCleanupMixin_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `kwargs["update_fields"]` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `update_fields` (0 vs 1).
  - `pre_save_instance (truy vấn DB)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số trường trong self._file_fields (0, 1, 2).
  - ``pre_save_instance` (truy vấn DB)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số trường trong `self._file_fields` (0, 1, 2).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._state.adding`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._state.adding` | bool | Norm (mặc định hợp lệ) | P1: True (bản ghi mới → bỏ qua cleanup); P2: False (cập nhật) | — | Không có biên số – chỉ phân hoạch |
| `kwargs["update_fields"]` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/rỗng (kiểm tra tất cả _file_fields); P2: không giao với _file_fields (bỏ qua cleanup); P3: có giao với _file_fields (kiểm tra cleanup) | — | số phần tử `update_fields` (0 vs 1) |
| `pre_save_instance (truy vấn DB)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tồn tại, old_value khác new_value.path → gọi _schedule_file_cleanup; P2: tồn tại, old_value là None hoặc cùng path hoặc new_value là None → không cleanup; P3: ném ObjectDoesNotExist → gọi super().save trực tiếp | — | số trường trong self._file_fields (0, 1, 2) |
| ``pre_save_instance` (truy vấn DB)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số trường trong `self._file_fields` (0, 1, 2) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-055-BB-01` | Phân hoạch | adding: P1 | _state.adding=True | save() | Gọi super().save(), không gọi objects.get hay _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-02` | Phân hoạch | adding: P2; update_fields: P2 | _state.adding=False, _file_fields=("avatar",) | save(update_fields=["name"]) | Gọi super().save(), không gọi objects.get hay _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-03` | Phân hoạch | adding: P2; update_fields: P3; pre_save: P1 | old.avatar.path="/old.png", new.avatar.path="/new.png" | save(update_fields=["avatar"]) | Gọi super().save() và _schedule_file_cleanup(field="avatar", path="/old.png") | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-04` | Phân hoạch | adding: P2; update_fields: P1; pre_save: P2 | old.avatar.path="/same.png", new.avatar.path="/same.png" | save() | Gọi super().save(), không gọi _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-05` | Phân hoạch | adding: P2; update_fields: P1; pre_save: P3 | objects.get ném ObjectDoesNotExist | save() | Gọi super().save(), không gọi _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-06` | Biên | self._file_fields độ dài 0 (()) | _state.adding=False, _file_fields=() | save() | Gọi super().save(), 0 lần cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-07` | Cận biên | self._file_fields độ dài 1 (thay đổi path) | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save() | Gọi _schedule_file_cleanup đúng 1 lần cho "f1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-08` | Cận biên | self._file_fields độ dài 2 (cả 2 thay đổi path) | _file_fields=("f1", "f2"), cả 2 đổi path | save() | Gọi _schedule_file_cleanup đúng 2 lần cho "f1" và "f2" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-09` | Biên | update_fields=[] (độ dài 0, falsy) | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save(update_fields=[]) | Không bỏ qua cleanup; gọi _schedule_file_cleanup cho "f1" | Đúng như kết quả mong đợi | **Pass** |
