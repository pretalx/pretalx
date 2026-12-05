# Kiểm thử Hộp đen hợp nhất — V2-154 (`remap_filters`)

- **File nguồn:** `src/pretalx/common/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_154_remap_filters.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Filters | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số phần tử của `filters`: 0 (rỗng), 1 (1 phần tử), 2 (nhiều phần tử) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* **maps.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Filters | P1: dict rỗng {} → {}; P2: dict có phần tử ánh xạ thành công (cả new_param và new_values đều khác rỗng) → giữ lại; P3: dict có phần tử ánh xạ ra new_param falsy hoặc new_values rỗng → bị loại bỏ | Không có |
| **maps | P1: các bảng ánh xạ chứa khóa khớp; P2: các bảng ánh xạ rỗng | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-154-BB-01` | Phân hoạch | filters: P1 ({}); maps: P2 | Các map rỗng | remap_filters({}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-02` | Phân hoạch | filters: P2; maps: P1 | track_map={1: obj(pk=10)} | remap_filters({'track': ['1']}, **maps) | {'track': ['10']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-03` | Phân hoạch | filters: P3 (new_values rỗng); maps: P2 | track_map={} | remap_filters({'track': ['99']}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-04` | Phân hoạch | filters: P3 (new_param là None); maps: P2 | question_map={} | remap_filters({'question_5': ['yes']}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-05` | Phân hoạch | filters: P2 + P3 kết hợp; maps: P1 | track_map={1: obj(pk=10)}, tag_map={} | remap_filters({'track': ['1'], 'tags': ['99'], 'state': ['accepted']}, **maps) | {'track': ['10'], 'state': ['accepted']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-06` | Biên | len(filters) = 0 (min, vòng lặp 0 lần) | Các map rỗng | remap_filters({}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-07` | Cận biên | len(filters) = 1 (min+1, vòng lặp 1 lần) | track_map={1: obj(pk=10)} | remap_filters({'track': ['1']}, **maps) | {'track': ['10']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-08` | Cận biên | len(filters) = 2 (nhiều phần tử, vòng lặp 2 lần) | track_map={1: obj(pk=10)}, tag_map={2: obj(pk=20)} | remap_filters({'track': ['1'], 'tags': ['2']}, **maps) | {'track': ['10'], 'tags': ['20']} | Đúng như kết quả mong đợi | **Pass** |
