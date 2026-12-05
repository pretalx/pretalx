# Kiểm thử Hộp đen hợp nhất — V2-201 (`event_speaker_urls`)

- **File nguồn:** `src/pretalx/agenda/html_export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_201_event_speaker_urls.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Event.speakers | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số phần tử `len(event.speakers)`: 0, 1, 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.speakers | P1: danh sách rỗng [] → generator rỗng; P2: danh sách có ≥ 1 speaker có đủ urls.public và urls.talks_ical → yield 2 URL mỗi speaker | P3: None (không iterable) → TypeError; P4: speaker thiếu thuộc tính urls → AttributeError |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-201-BB-01` | Phân hoạch | event.speakers: P1 | event.speakers = [] | list(event_speaker_urls(event)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-02` | Phân hoạch | event.speakers: P2 | event.speakers có 2 speaker hợp lệ | list(event_speaker_urls(event)) | [s1.public, s1.ical, s2.public, s2.ical] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-03` | Phân hoạch | event.speakers: P3 (Invalid) | event.speakers = None | list(event_speaker_urls(event)) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-04` | Phân hoạch | event.speakers: P4 (Invalid) | speaker thiếu thuộc tính urls | list(event_speaker_urls(event)) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-05` | Biên | len(event.speakers) = 0 (min) | event.speakers = [] | list(event_speaker_urls(event)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-06` | Cận biên | len(event.speakers) = 1 (min+1) | event.speakers gồm 1 speaker | list(event_speaker_urls(event)) | [s1.public, s1.ical] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-07` | Cận biên | len(event.speakers) = 2 (lặp nhiều lần) | event.speakers gồm 2 speaker | list(event_speaker_urls(event)) | [s1.public, s1.ical, s2.public, s2.ical] | Đúng như kết quả mong đợi | **Pass** |
