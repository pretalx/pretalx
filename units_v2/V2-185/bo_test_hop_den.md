# Bộ kiểm thử Hộp đen hợp nhất — V2-185 (`SpeakerProfileForm.save`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_185_SpeakerProfileForm_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-185-BB-01` | Phân hoạch yếu | fields: P1 (không có avatar/availabilities); name: P1 | super().save, apply_speaker_profile_changes, transaction.atomic được stub | fields={}, cleaned_data={"name": "Alice"}, initial={"email": "old@x.com"} | instance.name == "Alice", gọi super().save(commit=True), gọi apply_speaker_profile_changes(instance, changed_data, old_email="old@x.com"), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-02` | Phân hoạch yếu | fields: P2 (chỉ có "avatar") | Stub sẵn | fields={"avatar": avatar_field}, cleaned_data={"name": "Bob", "avatar": "img.png"} | Gọi avatar_field.save(instance, user, "img.png"), gọi apply_speaker_profile_changes, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-03` | Phân hoạch yếu | fields: P3 (chỉ có "availabilities") | Stub sẵn | fields={"availabilities": avail_field}, cleaned_data={"name": "Carol", "availabilities": ["slot1"]} | Gọi avail_field.save(instance, ["slot1"]), gọi apply_speaker_profile_changes, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-04` | Phân hoạch yếu | fields: P4 (có cả hai) | Stub sẵn | fields={"avatar": avatar_field, "availabilities": avail_field} | Gọi cả avatar_field.save(...) và avail_field.save(...), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-05` | Phân hoạch yếu | cleaned_data["name"]: P2 (thiếu "name") | Stub sẵn | cleaned_data={} | Ném KeyError("name") | Đúng như kết quả mong đợi | **Pass** |
