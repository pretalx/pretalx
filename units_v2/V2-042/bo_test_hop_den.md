# Bộ kiểm thử Hộp đen hợp nhất — V2-042 (`ScheduleView.get`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_042_ScheduleView_get.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Accept header`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Accept header` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thiếu/rỗng; P2: '*/*' (có space); P3: chứa text/html hoặc */* kèm khác; P4: text/plain; P5: application/xml\|text/xml; P6: application/json; P7: loại khác (image/png) | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U102-BB-01` | Phân hoạch | Accept header: P1 | event có schedule công khai | GET không header Accept | Trả về get_text(): response text/plain (lịch ASCII) | Đúng như kết quả mong đợi | **Pass** |
| `U102-BB-02` | Phân hoạch | Accept header: P2 | như trên | Accept=' */* ' | Trả về get_text() (strip khớp '*/*') | Đúng như kết quả mong đợi | **Pass** |
| `U102-BB-03` | Phân hoạch | Accept header: P3 | như trên | Accept='text/html,application/xhtml+xml' | Gọi super().get(): HTML 200 render template schedule | Đúng như kết quả mong đợi | **Pass** |
| `U102-BB-04` | Phân hoạch | Accept header: P4 | như trên | Accept='text/plain' | Trả về get_text() | Đúng như kết quả mong đợi | **Pass** |
| `U102-BB-05` | Phân hoạch | Accept header: P5 | như trên | Accept='application/xml' | HttpResponseRedirect status 303, Location = event.urls.frab_xml.full() | Đúng như kết quả mong đợi | **Pass** |
| `U102-BB-06` | Phân hoạch | Accept header: P6 | như trên | Accept='application/json' | Redirect 303 tới event.urls.frab_json.full() | Đúng như kết quả mong đợi | **Pass** |
| `U102-BB-07` | Phân hoạch | Accept header: P7 | như trên | Accept='image/png' | Rơi về super().get(): HTML 200 | Đúng như kết quả mong đợi | **Pass** |
