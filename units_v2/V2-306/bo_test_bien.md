# V2-306 · `WriteSessionMailForm.speaker_only_recipients` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 142–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``cleaned_data["speakers"]``, ``cleaned_data["submissions"]``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.cleaned_data``, ``self.has_filters``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``cleaned_data["speakers"]`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(speakers)`: 0 (biên rỗng), 1 (cận biên) | Xét biên mạnh (OFAT) |
| ``cleaned_data["submissions"]`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(submissions)`: 0 (biên rỗng), 1 (cận biên) | Xét biên mạnh (OFAT) |
| ``self.cleaned_data`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.has_filters`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-306-BB-06 | Biên | `len(speakers) = 0` (biên rỗng) | `cleaned_data={"speakers": [], "submissions": []}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-07 | Cận biên | `len(speakers) = 1`, `len(submissions) = 0` | `cleaned_data={"speakers": ["s1"], "submissions": []}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-08 | Cận biên | `len(speakers) = 1`, `len(submissions) = 1` | `cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
