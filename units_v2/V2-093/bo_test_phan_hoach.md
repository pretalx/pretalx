# V2-093 · `guess_schedule_version` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 26–40)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_093_guess_schedule_version.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event.current_schedule.version``, ``event.current_schedule``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``event.current_schedule.version``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.current_schedule` | P1: `None` → `"0.1"`; P2: có lịch hiện tại (`.version`) | — | không có biên số – chỉ phân hoạch |
| `event.current_schedule.version` | P1: chứa dấu phân cách (`,`, `.`, `-`, `_`) và hậu tố là chữ số → tăng hậu tố lên +1; P2: chứa dấu phân cách nhưng hậu tố không phải chữ số → `""`; P3: không có dấu phân cách và là chuỗi chữ số → tăng lên +1; P4: không có dấu phân cách và không phải chữ số / chuỗi rỗng → `""` | — | độ dài chuỗi/hậu tố: `0` (`""`, `"1."`) và `1` (`"0"`, `"1.0"`); giá trị số hậu tố `0`, `1`, `9`→`10` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-093-BB-01 | `current_schedule`: P1 (`None`) | `event.current_schedule=None` | `guess_schedule_version(event)` | `"0.1"` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-02 | `current_schedule`: P2; `version`: P1 (dấu `.`) | `version="1.2"` | `guess_schedule_version(event)` | `"1.3"` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-03 | `current_schedule`: P2; `version`: P1 (dấu `,`, `-`, `_`) | `version="1,4"` / `"v1-9"` / `"rel_2"` | `guess_schedule_version(event)` | `"1,5"` / `"v1-10"` / `"rel_3"` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-04 | `current_schedule`: P2; `version`: P2 (hậu tố không phải số) | `version="1.alpha"` | `guess_schedule_version(event)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-05 | `current_schedule`: P2; `version`: P3 (thuần chữ số, không dấu phân cách) | `version="5"` | `guess_schedule_version(event)` | Mong đợi `"6"`; thực tế trả về `"_6"` do biến `separator` giữ giá trị cuối `"_"` sau vòng lặp `for` [NGHI LỖI] | XFAIL (NGHI LỖI: biến vòng lặp `separator` bị rò thành `"_"` khi không có dấu phân cách) | XFAIL |
| V2-093-BB-06 | `current_schedule`: P2; `version`: P4 (chữ, không dấu phân cách) | `version="draft"` | `guess_schedule_version(event)` | `""` | Đúng như kết quả mong đợi | Pass |
