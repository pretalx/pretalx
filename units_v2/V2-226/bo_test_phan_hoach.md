# U182 · `RequestRequire.get_help_text` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/forms.py` (dòng 161–181)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U182_RequestRequire_get_help_text.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `min_length`, `max_length`, `text`, `count_in`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`min_length`, `max_length`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| min_length | P1: None/0; P2: >0 | - | 0, 1, 2 |
| max_length | P1: None/0; P2: >0 | - | 0, 1, 2 |
| text | P1: rỗng; P2: chuỗi | - | không có biên số – chỉ phân hoạch |
| count_in | P1: 'chars'; P2: 'words' | P3: giá trị khác (KeyError) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U182-BB-01 | min_length: P1; max_length: P1; text: P2; count_in: P1 | - | get_help_text('Hi', None, None, 'chars') | Trả về 'Hi' nguyên văn | Đúng như kết quả mong đợi | Pass |
| U182-BB-02 | min_length: P2; max_length: P2; text: P2; count_in: P1 | - | get_help_text('Intro', 10, 20, 'chars') | 'Intro Please write between 10 and 20 characters.' | Đúng như kết quả mong đợi | Pass |
| U182-BB-03 | min_length: P1; max_length: P2; text: P1; count_in: P2 | - | get_help_text('', None, 50, 'words') | 'Please write at most 50 words.' | Đúng như kết quả mong đợi | Pass |
| U182-BB-04 | min_length: P2; max_length: P2; count_in: P3 | - | get_help_text('', 1, 2, 'lines') | Mong đợi ValueError có thông báo rõ [NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp] | XFAIL (NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp) | XFAIL |
