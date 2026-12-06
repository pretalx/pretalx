# Kiểm thử Hộp đen hợp nhất — V2-253 (`drop_sensitive_keys`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_253_drop_sensitive_keys.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ sâu lồng từ điển (data) | Số nguyên (bước nhảy 1) | 1 cấp lồng | 0 cấp (từ điển phẳng, min, không thể < 0), 1 cấp (lồng 1 lớp), 2 cấp (lồng 2 lớp) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kiểu dữ liệu (data), Tên khóa trong từ điển.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kiểu dữ liệu (data) | P1: từ điển (dict) → lọc khóa và đệ quy; P2: không phải từ điển (chuỗi, None, danh sách) → trả về nguyên giá trị | không có |
| Tên khóa trong từ điển | P1: không chứa từ nhạy cảm ('password', 'secret', 'api_key') → giữ lại; P2: chứa từ nhạy cảm (kể cả chuỗi con) → loại bỏ | không có |
| Độ sâu lồng từ điển (data) | P1: từ điển lồng từ điển → đệ quy lọc mọi cấp | P2: từ điển nằm trong danh sách (list) → không đệ quy lọc bên trong [NGHI LỖI] |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-253-BB-01` | Phân hoạch | kiểu dữ liệu: P1; tên khóa: P1; độ sâu lồng: P1 | - | data={'title':4,'mail':{'host':'h'}} | Trả về {'title':4,'mail':{'host':'h'}} (bản sao, không loại khóa nào) | Đúng như kết quả mong đợi | **Pass** |
| `V2-253-BB-02` | Phân hoạch | kiểu dữ liệu: P1; tên khóa: P2 | - | data={'smtp_password_hint':1,'client_secret':2,'api_key':3,'password':'x'} | Trả về {} (mọi khóa chứa chuỗi con nhạy cảm bị loại) | Đúng như kết quả mong đợi | **Pass** |
| `V2-253-BB-03` | Phân hoạch | kiểu dữ liệu: P2 | - | data='plain'; data=None | Trả về 'plain'; None | Đúng như kết quả mong đợi | **Pass** |
| `V2-253-BB-04` | Phân hoạch | độ sâu lồng: P2 | - | data={'items':[{'password':'x'}]} | Mong đợi khóa nhạy cảm trong list cũng bị loại; thực tế trả nguyên {'items':[{'password':'x'}]} [NGHI LỖI: không đệ quy vào list] | Fail (NGHI LỖI: không đệ quy vào list) | **Fail** |
| `V2-253-BB-05` | Biên | độ sâu lồng = 0 (từ điển phẳng, min, không thể < 0); tên khóa: P2 | - | data={'name':'A','password':'x'} | Trả về {'name':'A'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-253-BB-06` | Cận biên | độ sâu lồng = 1 (lồng 1 lớp) | - | data={'mail':{'password':'x','host':'h'}} | Trả về {'mail':{'host':'h'}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-253-BB-07` | Cận biên | độ sâu lồng = 2 (lồng 2 lớp) | - | data={'a':{'b':{'secret':1,'c':2}}} | Trả về {'a':{'b':{'c':2}}} | Đúng như kết quả mong đợi | **Pass** |
