# Kiểm thử Hộp đen hợp nhất — V2-055 (`FileCleanupMixin.save`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_055_FileCleanupMixin_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử danh sách trường cập nhật (update_fields) | Số lượng phần tử (bước nhảy 1) | 1 trường | 0, 1 (không thể < 0) |
| Số trường file của model (self._file_fields) | Số lượng phần tử (bước nhảy 1) | 1 trường | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái tạo mới (self._state.adding), Bản ghi cũ trong CSDL (pre_save_instance).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái tạo mới (self._state.adding) | P1: True (bản ghi mới → bỏ qua dọn file); P2: False (cập nhật) | — |
| Danh sách trường cập nhật (update_fields) | P1: None hoặc rỗng (kiểm tra tất cả _file_fields); P2: không giao với _file_fields (bỏ qua dọn file); P3: có giao với _file_fields (kiểm tra dọn file) | — |
| Số trường file của model (self._file_fields) | P1: 0 trường; P2: 1 trường; P3: ≥ 2 trường | — |
| Bản ghi cũ trong CSDL (pre_save_instance) | P1: tồn tại, đường dẫn file cũ khác mới → gọi _schedule_file_cleanup; P2: tồn tại, file cũ rỗng hoặc cùng đường dẫn hoặc file mới rỗng → không dọn file; P3: ném ObjectDoesNotExist → gọi super().save trực tiếp | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-055-BB-01` | Phân hoạch | adding: P1 | _state.adding=True | save() | Gọi super().save(), không gọi objects.get hay _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-02` | Phân hoạch | adding: P2; update_fields: P2 | _state.adding=False, _file_fields=("avatar",) | save(update_fields=["name"]) | Gọi super().save(), không gọi objects.get hay _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-03` | Phân hoạch | adding: P2; update_fields: P3; pre_save: P1 | old.avatar.path="/old.png", new.avatar.path="/new.png" | save(update_fields=["avatar"]) | Gọi super().save() và _schedule_file_cleanup(field="avatar", path="/old.png") | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-04` | Phân hoạch | adding: P2; update_fields: P1; pre_save: P2 | old.avatar.path="/same.png", new.avatar.path="/same.png" | save() | Gọi super().save(), không gọi _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-05` | Phân hoạch | adding: P2; update_fields: P1; pre_save: P3 | objects.get ném ObjectDoesNotExist | save() | Gọi super().save(), không gọi _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-06` | Biên | self._file_fields có 0 phần tử | _state.adding=False, _file_fields=() | save() | Gọi super().save(), 0 lần cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-07` | Cận biên | self._file_fields có 1 phần tử | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save() | Gọi _schedule_file_cleanup đúng 1 lần cho "f1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-08` | Cận biên | self._file_fields có 2 phần tử | _file_fields=("f1", "f2"), cả 2 đổi path | save() | Gọi _schedule_file_cleanup đúng 2 lần cho "f1" và "f2" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-09` | Biên | update_fields có 0 phần tử ([]) | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save(update_fields=[]) | Không bỏ qua cleanup; gọi _schedule_file_cleanup cho "f1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-10` | Cận biên | update_fields có 1 phần tử (['f1']) | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save(update_fields=["f1"]) | Có giao với _file_fields; gọi _schedule_file_cleanup cho "f1" | Đúng như kết quả mong đợi | **Pass** |
