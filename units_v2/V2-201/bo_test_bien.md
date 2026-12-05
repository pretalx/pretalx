# V2-201 · `event_speaker_urls` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 93–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_201_event_speaker_urls.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``event.speakers``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``event.speakers`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `len(event.speakers)`: 0, 1, 2 | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-201-BB-05 | Biên | `len(event.speakers) = 0` (min, 0 phần tử) | `event.speakers = []` | `list(event_speaker_urls(event))` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-06 | Cận biên | `len(event.speakers) = 1` (min+1, 1 phần tử) | `event.speakers` gồm 1 speaker | `list(event_speaker_urls(event))` | Danh sách 2 URL (`[public, talks_ical]`) | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-07 | Cận biên | `len(event.speakers) = 2` (lặp nhiều lần, 2 phần tử) | `event.speakers` gồm 2 speaker | `list(event_speaker_urls(event))` | Danh sách 4 URL đúng thứ tự | Đúng như kết quả mong đợi | Pass |
