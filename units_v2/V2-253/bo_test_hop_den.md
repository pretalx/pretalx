# Kiểm thử Hộp đen hợp nhất — V2-253 (`drop_sensitive_keys`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_253_drop_sensitive_keys.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ sâu lồng | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | độ sâu 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kiểu data, Khóa.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kiểu data | P1: dict; P2: không phải dict (str, None, list) → trả nguyên | — |
| Khóa | P1: không chứa 'password'/'secret'/'api_key' → giữ; P2: chứa (kể cả chuỗi con) → loại | — |
| Độ sâu lồng | P1: dict lồng dict → đệ quy | P2: dict nằm trong list → không đệ quy |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U232-BB-01` | Phân hoạch | kiểu data: P1; khóa: P1; độ sâu lồng: P1 | - | data={'title':4,'mail':{'host':'h'}} | Trả về {'title':4,'mail':{'host':'h'}} (bản sao, không loại khóa nào) | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-02` | Phân hoạch | kiểu data: P1; khóa: P2 | - | data={'smtp_password_hint':1,'client_secret':2,'api_key':3,'password':'x'} | Trả về {} (mọi khóa chứa chuỗi con nhạy cảm bị loại) | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-03` | Phân hoạch | kiểu data: P2 | - | data='plain'; data=None | Trả về 'plain'; None | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-04` | Phân hoạch | độ sâu lồng: P2 | - | data={'items':[{'password':'x'}]} | Mong đợi khóa nhạy cảm trong list cũng bị loại; thực tế trả nguyên {'items':[{'password':'x'}]} [NGHI LỖI: không đệ quy vào list] | XFAIL (NGHI LỖI: không đệ quy vào list) | **XFAIL** |
| `U232-BB-05` | Biên | độ sâu lồng: độ sâu 0 (dict phẳng); khóa: P2 | - | data={'name':'A','password':'x'} | Trả về {'name':'A'} | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-06` | Cận biên | độ sâu lồng: độ sâu 1 | - | data={'mail':{'password':'x','host':'h'}} | Trả về {'mail':{'host':'h'}} | Đúng như kết quả mong đợi | **Pass** |
| `U232-BB-07` | Cận biên | độ sâu lồng: độ sâu 2 | - | data={'a':{'b':{'secret':1,'c':2}}} | Trả về {'a':{'b':{'c':2}}} | Đúng như kết quả mong đợi | **Pass** |
