# V2-313 · `OutboxMailTable.value_to_recipients` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_313_OutboxMailTable_value_to_recipients.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``record.to_speakers.all()``, ``record.to``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``record.to_speakers.all()``, ``record.to``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `record.to_speakers.all()` | P1: rỗng (`[]`); P2: không rỗng (≥ 1 speaker) | không có | số lượng speaker: 0 (biên rỗng), 1 (cận biên), 2 (nhiều phần tử) |
| `record.to` | P1: rỗng (`""`, `None`) → không nối thêm; P2: chuỗi không rỗng → nối thêm vào cuối danh sách | không có | độ dài `len(record.to)`: 0 (`""`), 1 (`"a"`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-313-BB-01 | `to_speakers`: P2; `record.to`: P2 | `to_speakers=[Alice, Bob]`, `record.to="cc@example.com"` | `value_to_recipients(record)` | Trả về `["Alice", "Bob", "cc@example.com"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-02 | `to_speakers`: P2; `record.to`: P1 (`""`) | `to_speakers=[Alice]`, `record.to=""` | `value_to_recipients(record)` | Trả về `["Alice"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-03 | `to_speakers`: P1 (`[]`); `record.to`: P2 | `to_speakers=[]`, `record.to="only@example.com"` | `value_to_recipients(record)` | Trả về `["only@example.com"]` | Đúng như kết quả mong đợi | Pass |
| V2-313-BB-04 | `to_speakers`: P1 (`[]`); `record.to`: P1 (`None`) | `to_speakers=[]`, `record.to=None` | `value_to_recipients(record)` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
