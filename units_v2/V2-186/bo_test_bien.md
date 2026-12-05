# V2-186 · `SpeakerInviteForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 233–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_186_SpeakerInviteForm_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``data["subject"]` (từ `super().clean()`)`, ``data["text"]` (từ `super().clean()`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``data["subject"]` (từ `super().clean()`)` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `subject`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra) | Xét biên mạnh (OFAT) |
| ``data["text"]` (từ `super().clean()`)` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `text`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-186-BB-06 | Biên | `len(data["subject"]) == 0`, `len(data["text"]) == 0` (min) | `super().clean()` trả về `{"subject": "", "text": ""}` | `SpeakerInviteForm.clean(form)` | Không gọi `validate_invitation_text`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-07 | Cận biên | `len(data["subject"]) == 1` (min+1), `len(data["text"]) == 0` | `super().clean()` trả về `{"subject": "a", "text": ""}` | `SpeakerInviteForm.clean(form)` | Chỉ gọi `validate_invitation_text("a", placeholders, require_invitation_link=False)`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-186-BB-08 | Cận biên | `len(data["subject"]) == 0`, `len(data["text"]) == 1` (min+1) | `super().clean()` trả về `{"subject": "", "text": "b"}` | `SpeakerInviteForm.clean(form)` | Chỉ gọi `validate_invitation_text("b", placeholders, require_invitation_link=True)`, trả về `data` | Đúng như kết quả mong đợi | Pass |
