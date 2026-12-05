# Bộ kiểm thử Hộp đen hợp nhất — V2-269 (`EmailAlternativeString.__init__`)

- **File nguồn:** `src/pretalx/common/text/formatting.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_269_EmailAlternativeString___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `plain`, `html`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `plain` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: kiểu str (chuỗi thường hoặc chuỗi rỗng) | P2: không phải str (ví dụ int, None, bytes) → TypeError | không có biên số – chỉ phân hoạch |
| `html` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: kiểu str (chuỗi thường hoặc chuỗi rỗng) | P2: không phải str (ví dụ None, int, bytes) → TypeError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-269-BB-01` | Phân hoạch | plain: P1; html: P1 | Không | EmailAlternativeString("Hello", "<p>Hello</p>") | Khởi tạo thành công, obj.plain == "Hello" và obj.html == "<p>Hello</p>" | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-02` | Phân hoạch | plain: P1 (rỗng); html: P1 (rỗng) | Không | EmailAlternativeString("", "") | Khởi tạo thành công, obj.plain == "" và obj.html == "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-03` | Phân hoạch | plain: P2; html: P1 | Không | EmailAlternativeString(123, "<p>Hi</p>") | Ném TypeError với thông báo chứa plain='int', html='str' | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-04` | Phân hoạch | plain: P1; html: P2 | Không | EmailAlternativeString("Hi", None) | Ném TypeError với thông báo chứa plain='str', html='NoneType' | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-05` | Phân hoạch | plain: P2; html: P2 | Không | EmailAlternativeString(b"a", b"b") | Ném TypeError với thông báo chứa plain='bytes', html='bytes' | Đúng như kết quả mong đợi | **Pass** |
