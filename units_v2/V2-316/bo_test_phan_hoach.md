# V2-316 · `SpeakerTable.get_visible_submissions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 323–335)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_316_SpeakerTable_get_visible_submissions.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.paginated_rows`, `record`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`self.paginated_rows`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record | P1: đã có thuộc tính `visible_submissions` → trả về trực tiếp không prefetch; P2: chưa có thuộc tính `visible_submissions` và thuộc `self.paginated_rows` → gọi `prefetch_related_objects` rồi trả về | P3: chưa có `visible_submissions` và không nằm trong `self.paginated_rows` → `AttributeError` | không có biên số trên `record` |
| self.paginated_rows | P1: danh sách có ≥ 1 dòng chứa `record` | P2: danh sách rỗng `[]` khi `record` chưa có `visible_submissions` → `AttributeError` | độ dài `len(self.paginated_rows)`: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-316-BB-01 | record: P1 | `record.visible_submissions = [sub1]`; `self.paginated_rows = []` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Trả về `[sub1]`, không gọi `prefetch_related_objects` | Đúng như kết quả mong đợi | Pass |
| V2-316-BB-02 | record: P2; self.paginated_rows: P1 | `record` chưa có `visible_submissions`; `self.paginated_rows = [row(record)]`; stub `prefetch_related_objects` gán `visible_submissions = [sub1, sub2]` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Gọi `prefetch_related_objects` đúng tham số `submissions_for_user(event, user).order_by("title")` và trả về `[sub1, sub2]` | Đúng như kết quả mong đợi | Pass |
| V2-316-BB-03 | record: P3; self.paginated_rows: P2 | `record` chưa có `visible_submissions`; `self.paginated_rows = []` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Gọi `prefetch_related_objects` với `[]` và phát sinh `AttributeError` | Đúng như kết quả mong đợi | Pass |
