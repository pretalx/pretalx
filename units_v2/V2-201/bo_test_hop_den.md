# Bộ kiểm thử Hộp đen hợp nhất — V2-201 (`event_speaker_urls`)

- **File nguồn:** `src/pretalx/agenda/html_export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_201_event_speaker_urls.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.speakers` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `len(event.speakers)`: 0, 1, 2.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.speakers` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng [] → generator rỗng; P2: danh sách có ≥ 1 speaker có đủ urls.public và urls.talks_ical → yield 2 URL mỗi speaker | P3: None (không iterable) → TypeError; P4: speaker thiếu thuộc tính urls → AttributeError | số phần tử `len(event.speakers)`: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-201-BB-01` | Phân hoạch | event.speakers: P1 | event.speakers = [] | list(event_speaker_urls(event)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-02` | Phân hoạch | event.speakers: P2 | event.speakers có 2 speaker hợp lệ | list(event_speaker_urls(event)) | [s1.public, s1.ical, s2.public, s2.ical] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-03` | Phân hoạch | event.speakers: P3 (Invalid) | event.speakers = None | list(event_speaker_urls(event)) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-04` | Phân hoạch | event.speakers: P4 (Invalid) | speaker thiếu thuộc tính urls | list(event_speaker_urls(event)) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-05` | Biên | len(event.speakers) = 0 (min) | event.speakers = [] | list(event_speaker_urls(event)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-06` | Cận biên | len(event.speakers) = 1 (min+1) | event.speakers gồm 1 speaker | list(event_speaker_urls(event)) | [s1.public, s1.ical] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-07` | Cận biên | len(event.speakers) = 2 (lặp nhiều lần) | event.speakers gồm 2 speaker | list(event_speaker_urls(event)) | [s1.public, s1.ical, s2.public, s2.ical] | Đúng như kết quả mong đợi | **Pass** |
