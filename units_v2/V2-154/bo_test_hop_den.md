# Bộ kiểm thử Hộp đen hợp nhất — V2-154 (`remap_filters`)

- **File nguồn:** `src/pretalx/common/receivers.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_154_remap_filters.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `filters` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử của `filters`: 0 (rỗng), 1 (1 phần tử), 2 (nhiều phần tử).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `**maps`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `filters` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dict rỗng {} → {}; P2: dict có phần tử ánh xạ thành công (cả new_param và new_values đều khác rỗng) → giữ lại; P3: dict có phần tử ánh xạ ra new_param falsy hoặc new_values rỗng → bị loại bỏ | Không có | số phần tử của `filters`: 0 (rỗng), 1 (1 phần tử), 2 (nhiều phần tử) |
| `**maps` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: các bảng ánh xạ chứa khóa khớp; P2: các bảng ánh xạ rỗng | Không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-154-BB-01` | Phân hoạch | filters: P1 ({}); maps: P2 | Các map rỗng | remap_filters({}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-02` | Phân hoạch | filters: P2; maps: P1 | track_map={1: obj(pk=10)} | remap_filters({'track': ['1']}, **maps) | {'track': ['10']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-03` | Phân hoạch | filters: P3 (new_values rỗng); maps: P2 | track_map={} | remap_filters({'track': ['99']}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-04` | Phân hoạch | filters: P3 (new_param là None); maps: P2 | question_map={} | remap_filters({'question_5': ['yes']}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-05` | Phân hoạch | filters: P2 + P3 kết hợp; maps: P1 | track_map={1: obj(pk=10)}, tag_map={} | remap_filters({'track': ['1'], 'tags': ['99'], 'state': ['accepted']}, **maps) | {'track': ['10'], 'state': ['accepted']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-06` | Biên | len(filters) = 0 (min, vòng lặp 0 lần) | Các map rỗng | remap_filters({}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-07` | Cận biên | len(filters) = 1 (min+1, vòng lặp 1 lần) | track_map={1: obj(pk=10)} | remap_filters({'track': ['1']}, **maps) | {'track': ['10']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-08` | Cận biên | len(filters) = 2 (nhiều phần tử, vòng lặp 2 lần) | track_map={1: obj(pk=10)}, tag_map={2: obj(pk=20)} | remap_filters({'track': ['1'], 'tags': ['2']}, **maps) | {'track': ['10'], 'tags': ['20']} | Đúng như kết quả mong đợi | **Pass** |
