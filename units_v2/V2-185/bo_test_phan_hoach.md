# V2-185 · `SpeakerProfileForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 158–173)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_185_SpeakerProfileForm_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.fields` (sự có mặt của `"avatar"`, `"availabilities"`)`, ``self.cleaned_data["name"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.fields` (sự có mặt của `"avatar"`, `"availabilities"`) | P1: không có cả hai; P2: chỉ có `"avatar"`; P3: chỉ có `"availabilities"`; P4: có cả `"avatar"` và `"availabilities"` | không có | không có biên số – kiểm tra membership (`bool`) |
| `self.cleaned_data["name"]` | P1: có key `"name"` | P2: thiếu key `"name"` → `KeyError` | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-185-BB-01 | `fields`: P1 (không có avatar/availabilities); `name`: P1 | `super().save`, `apply_speaker_profile_changes`, `transaction.atomic` được stub | `fields={}`, `cleaned_data={"name": "Alice"}`, `initial={"email": "old@x.com"}` | `instance.name == "Alice"`, gọi `super().save(commit=True)`, gọi `apply_speaker_profile_changes(instance, changed_data, old_email="old@x.com")`, trả về `instance` | Đúng như kết quả mong đợi | Pass |
| V2-185-BB-02 | `fields`: P2 (chỉ có `"avatar"`) | Stub sẵn | `fields={"avatar": avatar_field}`, `cleaned_data={"name": "Bob", "avatar": "img.png"}` | Gọi `avatar_field.save(instance, user, "img.png")`, gọi `apply_speaker_profile_changes`, trả về `instance` | Đúng như kết quả mong đợi | Pass |
| V2-185-BB-03 | `fields`: P3 (chỉ có `"availabilities"`) | Stub sẵn | `fields={"availabilities": avail_field}`, `cleaned_data={"name": "Carol", "availabilities": ["slot1"]}` | Gọi `avail_field.save(instance, ["slot1"])`, gọi `apply_speaker_profile_changes`, trả về `instance` | Đúng như kết quả mong đợi | Pass |
| V2-185-BB-04 | `fields`: P4 (có cả hai) | Stub sẵn | `fields={"avatar": avatar_field, "availabilities": avail_field}` | Gọi cả `avatar_field.save(...)` và `avail_field.save(...)`, trả về `instance` | Đúng như kết quả mong đợi | Pass |
| V2-185-BB-05 | `cleaned_data["name"]`: P2 (thiếu `"name"`) | Stub sẵn | `cleaned_data={}` | Ném `KeyError("name")` | Đúng như kết quả mong đợi | Pass |
