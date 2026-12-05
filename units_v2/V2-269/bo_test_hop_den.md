# Kiểm thử Hộp đen hợp nhất — V2-269 (`EmailAlternativeString.__init__`)

- **File nguồn:** `src/pretalx/common/text/formatting.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_269_EmailAlternativeString___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Plain | P1: kiểu str (chuỗi thường hoặc chuỗi rỗng) | P2: không phải str (ví dụ int, None, bytes) → TypeError |
| Html | P1: kiểu str (chuỗi thường hoặc chuỗi rỗng) | P2: không phải str (ví dụ None, int, bytes) → TypeError |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-269-BB-01` | Phân hoạch | plain: P1; html: P1 | Không | EmailAlternativeString("Hello", "<p>Hello</p>") | Khởi tạo thành công, obj.plain == "Hello" và obj.html == "<p>Hello</p>" | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-02` | Phân hoạch | plain: P1 (rỗng); html: P1 (rỗng) | Không | EmailAlternativeString("", "") | Khởi tạo thành công, obj.plain == "" và obj.html == "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-03` | Phân hoạch | plain: P2; html: P1 | Không | EmailAlternativeString(123, "<p>Hi</p>") | Ném TypeError với thông báo chứa plain='int', html='str' | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-04` | Phân hoạch | plain: P1; html: P2 | Không | EmailAlternativeString("Hi", None) | Ném TypeError với thông báo chứa plain='str', html='NoneType' | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-05` | Phân hoạch | plain: P2; html: P2 | Không | EmailAlternativeString(b"a", b"b") | Ném TypeError với thông báo chứa plain='bytes', html='bytes' | Đúng như kết quả mong đợi | **Pass** |
