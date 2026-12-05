# V2-364 · `SpeakerLoginInfoForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 203–209)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_364_SpeakerLoginInfoForm_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.changed_data``, ``self.cleaned_data.get("contact_email")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.changed_data` | P1: chứa `"contact_email"` → cập nhật `speaker.email`, lưu và gọi `apply_speaker_profile_changes`; P2: không chứa `"contact_email"` → chỉ gọi `super().save()` | không có | không có biên số – chỉ phân hoạch |
| `self.cleaned_data.get("contact_email")` | P1: chuỗi không rỗng → gán `speaker.email` bằng chuỗi mới; P2: chuỗi rỗng `""` hoặc `None` → gán `speaker.email = None` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-364-BB-01 | `changed_data`: P1; `contact_email`: P1 | `transaction.Atomic`, `LoginInfoForm.save`, `apply_speaker_profile_changes` được stub | `changed_data=["contact_email"]`, `cleaned_data={"contact_email": "new@ex.com"}`, `speaker.email="old@ex.com"` | Gọi `super().save()`; `speaker.email == "new@ex.com"`; gọi `speaker.save(update_fields=["email"])`; gọi `apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com")` | Đúng như kết quả mong đợi | Pass |
| V2-364-BB-02 | `changed_data`: P1; `contact_email`: P2 | `transaction.Atomic`, `LoginInfoForm.save`, `apply_speaker_profile_changes` được stub | `changed_data=["contact_email"]`, `cleaned_data={"contact_email": ""}`, `speaker.email="old@ex.com"` | Gọi `super().save()`; `speaker.email is None`; gọi `speaker.save(update_fields=["email"])`; gọi `apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com")` | Đúng như kết quả mong đợi | Pass |
| V2-364-BB-03 | `changed_data`: P2 | `transaction.Atomic`, `LoginInfoForm.save`, `apply_speaker_profile_changes` được stub | `changed_data=["email"]`, `cleaned_data={"email": "u@ex.com"}`, `speaker.email="old@ex.com"` | Gọi `super().save()`; `speaker.email == "old@ex.com"` (không đổi); không gọi `speaker.save` và `apply_speaker_profile_changes` | Đúng như kết quả mong đợi | Pass |
