# U232 · `drop_sensitive_keys` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 29–36)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U232_drop_sensitive_keys.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `độ sâu lồng`, `kiểu data`, `khóa`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`độ sâu lồng`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kiểu data | P1: dict; P2: không phải dict (str, None, list) → trả nguyên | - | không có biên số – chỉ phân hoạch |
| khóa | P1: không chứa 'password'/'secret'/'api_key' → giữ; P2: chứa (kể cả chuỗi con) → loại | - | không có biên số – chỉ phân hoạch |
| độ sâu lồng | P1: dict lồng dict → đệ quy | P2: dict nằm trong list → không đệ quy | độ sâu 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U232-BB-01 | kiểu data: P1; khóa: P1; độ sâu lồng: P1 | - | data={'title':4,'mail':{'host':'h'}} | Trả về {'title':4,'mail':{'host':'h'}} (bản sao, không loại khóa nào) | Đúng như kết quả mong đợi | Pass |
| U232-BB-02 | kiểu data: P1; khóa: P2 | - | data={'smtp_password_hint':1,'client_secret':2,'api_key':3,'password':'x'} | Trả về {} (mọi khóa chứa chuỗi con nhạy cảm bị loại) | Đúng như kết quả mong đợi | Pass |
| U232-BB-03 | kiểu data: P2 | - | data='plain'; data=None | Trả về 'plain'; None | Đúng như kết quả mong đợi | Pass |
| U232-BB-04 | độ sâu lồng: P2 | - | data={'items':[{'password':'x'}]} | Mong đợi khóa nhạy cảm trong list cũng bị loại; thực tế trả nguyên {'items':[{'password':'x'}]} [NGHI LỖI: không đệ quy vào list] | XFAIL (NGHI LỖI: không đệ quy vào list) | XFAIL |
