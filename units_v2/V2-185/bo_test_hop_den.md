# Kiểm thử Hộp đen hợp nhất — V2-185 (`SpeakerProfileForm.save`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_185_SpeakerProfileForm_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-185-BB-01` | Phân hoạch yếu | fields: P1 (không có avatar/availabilities); name: P1 | super().save, apply_speaker_profile_changes, transaction.atomic được stub | fields={}, cleaned_data={"name": "Alice"}, initial={"email": "old@x.com"} | instance.name == "Alice", gọi super().save(commit=True), gọi apply_speaker_profile_changes(instance, changed_data, old_email="old@x.com"), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-02` | Phân hoạch yếu | fields: P2 (chỉ có "avatar") | Stub sẵn | fields={"avatar": avatar_field}, cleaned_data={"name": "Bob", "avatar": "img.png"} | Gọi avatar_field.save(instance, user, "img.png"), gọi apply_speaker_profile_changes, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-03` | Phân hoạch yếu | fields: P3 (chỉ có "availabilities") | Stub sẵn | fields={"availabilities": avail_field}, cleaned_data={"name": "Carol", "availabilities": ["slot1"]} | Gọi avail_field.save(instance, ["slot1"]), gọi apply_speaker_profile_changes, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-04` | Phân hoạch yếu | fields: P4 (có cả hai) | Stub sẵn | fields={"avatar": avatar_field, "availabilities": avail_field} | Gọi cả avatar_field.save(...) và avail_field.save(...), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-05` | Phân hoạch yếu | cleaned_data["name"]: P2 (thiếu "name") | Stub sẵn | cleaned_data={} | Ném KeyError("name") | Đúng như kết quả mong đợi | **Pass** |
