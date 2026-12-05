# U189 · `assert_rendered` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 24–42)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U189_assert_rendered.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `subject`, `text`, `text_html`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| subject | P1: FormattedString; P2: SafeString | P3: str thường; P4: None | không có biên số – chỉ phân hoạch |
| text | P1: FormattedString/SafeString | P2: str/None | không có biên số – chỉ phân hoạch |
| text_html | P1: None; P2: FormattedString/SafeString | P3: str thường | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U189-BB-01 | subject: P1; text: P1; text_html: P1 | - | FormattedString('S'), FormattedString('T'), None | Không lỗi (None) | Đúng như kết quả mong đợi | Pass |
| U189-BB-02 | subject: P2; text: P1; text_html: P2 | - | mark_safe('S'), FormattedString('T'), mark_safe('<p>T</p>') | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U189-BB-03 | subject: P3; text: P1; text_html: P1 | - | 'S', FormattedString('T'), None | TypeError 'Mail subject must be a FormattedString or SafeString, got str.' | Đúng như kết quả mong đợi | Pass |
| U189-BB-04 | subject: P4; text: P1; text_html: P1 | - | None, FormattedString('T'), None | TypeError 'Mail subject must be a FormattedString or SafeString, got NoneType.' | Đúng như kết quả mong đợi | Pass |
| U189-BB-05 | subject: P1; text: P2; text_html: P1 | - | FormattedString('S'), 'T', None | TypeError 'Mail text must be a FormattedString or SafeString, got str.' | Đúng như kết quả mong đợi | Pass |
| U189-BB-06 | subject: P1; text: P1; text_html: P3 | - | FormattedString('S'), FormattedString('T'), '<p>' | TypeError 'Mail text_html must be a FormattedString or SafeString or None, got str.' | Đúng như kết quả mong đợi | Pass |
