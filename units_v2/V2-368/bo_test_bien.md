# V2-368 · `SpeakerProfile.get_display_name` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/profile.py` (dòng 167–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_368_SpeakerProfile_get_display_name.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.name``, ``self.user` / `self.user.name``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``allow_empty``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.name`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `self.name`: 0 (`""`) vs 1 (`"A"`) | Xét biên mạnh (OFAT) |
| ``self.user` / `self.user.name`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `self.user.name`: 0 (`""`) vs 1 (`"B"`) | Xét biên mạnh (OFAT) |
| ``allow_empty`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-368-BB-06 | Biên | độ dài `self.name` = 0 (`""`), `self.user=None`, `allow_empty=False` | — | `self.name=""`, `self.user=None`, `allow_empty=False` | Trả về `"Unnamed speaker"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-07 | Cận biên | độ dài `self.name` = 1 (`"A"`), `self.user=None`, `allow_empty=False` | — | `self.name="A"`, `self.user=None`, `allow_empty=False` | Trả về `"A"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-08 | Biên | độ dài `self.user.name` = 0 (`""`), `self.name=""`, `allow_empty=False` | — | `self.name=""`, `self.user.name=""`, `allow_empty=False` | Trả về `"Unnamed speaker"` | Đúng như kết quả mong đợi | Pass |
| V2-368-BB-09 | Cận biên | độ dài `self.user.name` = 1 (`"B"`), `self.name=""`, `allow_empty=False` | — | `self.name=""`, `self.user.name="B"`, `allow_empty=False` | Trả về `"B"` | Đúng như kết quả mong đợi | Pass |
