# Bộ kiểm thử Hộp đen hợp nhất — V2-125 (`copy_slot`)

- **File nguồn:** `src/pretalx/schedule/domain/slot.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_125_copy_slot.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `slot._meta.fields` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `slot._meta.fields`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `schedule`, `save`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `slot._meta.fields` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: chỉ gồm 'id' và/hoặc 'schedule' (bỏ qua toàn bộ); P3: gồm trường thường (vd room_id, start) kèm 'id' và 'schedule' | — | số phần tử `slot._meta.fields`: 0, 1, 2 |
| `schedule` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đối tượng lịch đích bất kỳ → gán vào new_slot.schedule | — | Không có biên số – chỉ phân hoạch |
| `save` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True → gọi new_slot.save(); P2: False → không gọi new_slot.save() | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-125-BB-01` | Phân hoạch | fields: P1; schedule: P1; save: P1 | TalkSlot stub, fields=[] | copy_slot(slot, schedule=target_sched) | new_slot.schedule is target_sched, gọi save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-02` | Phân hoạch | fields: P2; schedule: P1; save: P2 | fields=[id, schedule], slot.id=10, slot.schedule='old' | copy_slot(slot, schedule=target_sched, save=False) | Không sao chép id và schedule từ slot, new_slot.schedule is target_sched, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-03` | Phân hoạch | fields: P3; schedule: P1; save: P1 | fields=[id, schedule, room, start] | copy_slot(slot, schedule=target_sched, save=True) | Sao chép room_id, start, bỏ qua id và schedule, gọi save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-04` | Phân hoạch | fields: P3; schedule: P1; save: P2 | fields=[room, end] | copy_slot(slot, schedule=target_sched, save=False) | Sao chép room_id, end, giữ schedule=target_sched, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-05` | Biên | số phần tử slot._meta.fields: 0 (min, vòng lặp 0 lần) | fields=[] | copy_slot(slot, schedule=target, save=False) | new_slot.schedule is target, không sao chép thêm thuộc tính nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-06` | Cận biên | số phần tử slot._meta.fields: 1 (min+1, vòng lặp 1 lần) | fields=[room] | copy_slot(slot, schedule=target, save=False) | Sao chép đúng 1 thuộc tính room_id | Đúng như kết quả mong đợi | **Pass** |
| `V2-125-BB-07` | Cận biên | số phần tử slot._meta.fields: 2 (vòng lặp 2 lần: 1 bỏ qua + 1 sao chép) | fields=[id, room] | copy_slot(slot, schedule=target, save=False) | Bỏ qua id, sao chép room_id | Đúng như kết quả mong đợi | **Pass** |
