# V2-316 · `SpeakerTable.get_visible_submissions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 323–335)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_316_SpeakerTable_get_visible_submissions.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `self.paginated_rows`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `record`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `self.paginated_rows` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `len(self.paginated_rows)`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `record` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-316-BB-04 | Cận biên | `len(self.paginated_rows) = 0` (min-1 cho tập chứa `record`) | `record` chưa có `visible_submissions`; `self.paginated_rows = []` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Gọi `prefetch_related_objects` với `[]` và phát sinh `AttributeError` | Đúng như kết quả mong đợi | Pass |
| V2-316-BB-05 | Biên | `len(self.paginated_rows) = 1` (min chứa `record`) | `record` chưa có `visible_submissions`; `self.paginated_rows = [row(record)]` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Prefetch danh sách 1 phần tử `[record]` và trả về `record.visible_submissions` | Đúng như kết quả mong đợi | Pass |
| V2-316-BB-06 | Cận biên | `len(self.paginated_rows) = 2` (min+1) | `record` chưa có `visible_submissions`; `self.paginated_rows = [row(record), row(other)]` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Prefetch danh sách 2 phần tử `[record, other]` và trả về `record.visible_submissions` | Đúng như kết quả mong đợi | Pass |
