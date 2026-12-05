# V2-269 · `EmailAlternativeString.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/formatting.py` (dòng 52–60)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_269_EmailAlternativeString___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `plain`, `html`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| plain | P1: kiểu `str` (chuỗi thường hoặc chuỗi rỗng) | P2: không phải `str` (ví dụ `int`, `None`, `bytes`) → `TypeError` | không có biên số – chỉ phân hoạch |
| html | P1: kiểu `str` (chuỗi thường hoặc chuỗi rỗng) | P2: không phải `str` (ví dụ `None`, `int`, `bytes`) → `TypeError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-269-BB-01 | plain: P1; html: P1 | Không | `EmailAlternativeString("Hello", "<p>Hello</p>")` | Khởi tạo thành công, `obj.plain == "Hello"` và `obj.html == "<p>Hello</p>"` | Đúng như kết quả mong đợi | Pass |
| V2-269-BB-02 | plain: P1 (rỗng); html: P1 (rỗng) | Không | `EmailAlternativeString("", "")` | Khởi tạo thành công, `obj.plain == ""` và `obj.html == ""` | Đúng như kết quả mong đợi | Pass |
| V2-269-BB-03 | plain: P2; html: P1 | Không | `EmailAlternativeString(123, "<p>Hi</p>")` | Ném `TypeError` với thông báo chứa `plain='int', html='str'` | Đúng như kết quả mong đợi | Pass |
| V2-269-BB-04 | plain: P1; html: P2 | Không | `EmailAlternativeString("Hi", None)` | Ném `TypeError` với thông báo chứa `plain='str', html='NoneType'` | Đúng như kết quả mong đợi | Pass |
| V2-269-BB-05 | plain: P2; html: P2 | Không | `EmailAlternativeString(b"a", b"b")` | Ném `TypeError` với thông báo chứa `plain='bytes', html='bytes'` | Đúng như kết quả mong đợi | Pass |
