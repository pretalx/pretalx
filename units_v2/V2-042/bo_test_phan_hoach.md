# U102 · `ScheduleView.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 143–172)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U102_ScheduleView_get.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Accept header`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Accept header | P1: thiếu/rỗng; P2: '*/*' (có space); P3: chứa text/html hoặc */* kèm khác; P4: text/plain; P5: application/xml¦text/xml; P6: application/json; P7: loại khác (image/png) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U102-BB-01 | Accept header: P1 | event có schedule công khai | GET không header Accept | Trả về get_text(): response text/plain (lịch ASCII) | Đúng như kết quả mong đợi | Pass |
| U102-BB-02 | Accept header: P2 | như trên | Accept=' */* ' | Trả về get_text() (strip khớp '*/*') | Đúng như kết quả mong đợi | Pass |
| U102-BB-03 | Accept header: P3 | như trên | Accept='text/html,application/xhtml+xml' | Gọi super().get(): HTML 200 render template schedule | Đúng như kết quả mong đợi | Pass |
| U102-BB-04 | Accept header: P4 | như trên | Accept='text/plain' | Trả về get_text() | Đúng như kết quả mong đợi | Pass |
| U102-BB-05 | Accept header: P5 | như trên | Accept='application/xml' | HttpResponseRedirect status 303, Location = event.urls.frab_xml.full() | Đúng như kết quả mong đợi | Pass |
| U102-BB-06 | Accept header: P6 | như trên | Accept='application/json' | Redirect 303 tới event.urls.frab_json.full() | Đúng như kết quả mong đợi | Pass |
| U102-BB-07 | Accept header: P7 | như trên | Accept='image/png' | Rơi về super().get(): HTML 200 | Đúng như kết quả mong đợi | Pass |
