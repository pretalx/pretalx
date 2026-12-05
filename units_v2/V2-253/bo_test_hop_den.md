# Bộ kiểm thử Hộp đen hợp nhất — V2-253 (`drop_sensitive_keys`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_253_drop_sensitive_keys.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `độ sâu lồng` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ sâu 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kiểu data`, `khóa`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kiểu data` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: dict; P2: không phải dict (str, None, list) → trả nguyên | - | Không có biên số – chỉ phân hoạch |
| `khóa` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: không chứa 'password'/'secret'/'api_key' → giữ; P2: chứa (kể cả chuỗi con) → loại | - | Không có biên số – chỉ phân hoạch |
| `độ sâu lồng` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dict lồng dict → đệ quy | P2: dict nằm trong list → không đệ quy | độ sâu 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U232-BB-01` | Phân hoạch | kiểu data: P1; khóa: P1; độ sâu lồng: P1 | - | data={'title':4,'mail':{'host':'h'}} | Trả về {'title':4,'mail':{'host':'h'}} (bản sao, không loại khóa nào) | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-02` | Phân hoạch | kiểu data: P1; khóa: P2 | - | data={'smtp_password_hint':1,'client_secret':2,'api_key':3,'password':'x'} | Trả về {} (mọi khóa chứa chuỗi con nhạy cảm bị loại) | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-03` | Phân hoạch | kiểu data: P2 | - | data='plain'; data=None | Trả về 'plain'; None | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-04` | Phân hoạch | độ sâu lồng: P2 | - | data={'items':[{'password':'x'}]} | Mong đợi khóa nhạy cảm trong list cũng bị loại; thực tế trả nguyên {'items':[{'password':'x'}]} [NGHI LỖI: không đệ quy vào list] | XFAIL (NGHI LỖI: không đệ quy vào list) | **XFAIL** |
| `U232-BB-05` | Biên | độ sâu lồng: độ sâu 0 (dict phẳng); khóa: P2 | - | data={'name':'A','password':'x'} | Trả về {'name':'A'} | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-06` | Cận biên | độ sâu lồng: độ sâu 1 | - | data={'mail':{'password':'x','host':'h'}} | Trả về {'mail':{'host':'h'}} | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-07` | Cận biên | độ sâu lồng: độ sâu 2 | - | data={'a':{'b':{'secret':1,'c':2}}} | Trả về {'a':{'b':{'c':2}}} | Đúng như kết quả mong đợi | **Pass** |
