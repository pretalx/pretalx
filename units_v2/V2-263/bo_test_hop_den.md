# Bộ kiểm thử Hộp đen hợp nhất — V2-263 (`ObjectTypeFilter.get_choices`)

- **File nguồn:** `src/pretalx/common/tables/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_263_ObjectTypeFilter_get_choices.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.event` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng `ContentType` trả về: 0 (biên dưới), 1 (cận biên dưới), 2 (cần sắp xếp).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None (falsy) → trả []; P2: event hợp lệ có 0 ContentType trong ActivityLog → trả []; P3: event hợp lệ có nhiều ContentType → danh sách FilterChoice sắp xếp tăng dần theo str(label) | không có | số lượng `ContentType` trả về: 0 (biên dưới), 1 (cận biên dưới), 2 (cần sắp xếp) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-263-BB-01` | Phân hoạch | self.event: P1 | self.event = None | ObjectTypeFilter.get_choices(fake) | Trả về [] và không truy vấn ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-02` | Phân hoạch | self.event: P2 | self.event = ev, ActivityLog/ContentType trả rỗng [] | ObjectTypeFilter.get_choices(fake) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-03` | Phân hoạch | self.event: P3 | self.event = ev, ContentType gồm id=2 (nhãn "Track") và id=1 (nhãn "Event") | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="1", label="Event"), FilterChoice(value="2", label="Track")] (đã sắp xếp tăng dần theo nhãn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-04` | Biên | số ContentType = 0 (biên dưới) | self.event = ev, ORM trả rỗng [] | ObjectTypeFilter.get_choices(fake) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-05` | Cận biên | số ContentType = 1 (cận biên dưới) | self.event = ev, ORM trả [ct(id=10, label="Room")] | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="10", label="Room")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-06` | Cận biên | số ContentType = 2 (ngược thứ tự nhãn) | self.event = ev, ORM trả [ct(id=5, label="Zeta"), ct(id=3, label="Alpha")] | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="3", label="Alpha"), FilterChoice(value="5", label="Zeta")] | Đúng như kết quả mong đợi | **Pass** |
