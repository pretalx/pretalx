# V2-381 · `replace_question_options` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 30–39)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_381_replace_question_options.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``options_data``, ``question``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``options_data``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `question` | P1: đối tượng câu hỏi có `options.all().delete()` và `options.create(...)` hợp lệ | | không có biên số – chỉ phân hoạch |
| `options_data` | P1: danh sách rỗng `[]`; P2: danh sách có ≥ 1 dict hợp lệ (`answer`, tùy chọn `position`, `identifier`) | P3: `None` (không thể duyệt → `TypeError`) | độ dài `options_data`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-381-BB-01 | `question`: P1; `options_data`: P1 | `transaction.atomic` được stub | `replace_question_options(question=q, options_data=[])` | Gọi `q.options.all().delete()`, không gọi `q.options.create`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-381-BB-02 | `question`: P1; `options_data`: P2 | `transaction.atomic` được stub | `replace_question_options(question=q, options_data=[{"answer": "Yes", "position": 0}, {"answer": "No", "position": 1, "identifier": "no"}])` | Xóa cũ trước, sau đó gọi `q.options.create` 2 lần đúng tham số theo thứ tự, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-381-BB-03 | `question`: P1; `options_data`: P3 | `transaction.atomic` được stub | `replace_question_options(question=q, options_data=None)` | Ném `TypeError` | Đúng như kết quả mong đợi | Pass |
