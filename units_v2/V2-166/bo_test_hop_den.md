# Kiểm thử Hộp đen hợp nhất — V2-166 (`redirect_view`)

- **File nguồn:** `src/pretalx/common/views/redirect.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_166_redirect_view.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.GET['url'] (chữ ký) | P1: chuỗi ký hợp lệ bằng Signer(salt='safe-redirect') | P2: thiếu tham số url hoặc chữ ký sai (BadSignature) → HTTP 400 |
| Scheme của URL sau giải ký | P1: thuộc ('http', 'https', 'ftp', 'ftps') (không phân biệt hoa/thường); P2: không có scheme (URL tương đối như /events/) | P3: scheme khác (javascript, data, mailto, ...) → HTTP 400 |
| Request.headers['referer'] | P1: cùng scheme & host với request → HttpResponseRedirect(url); P2: thiếu hoặc khác site → render 'common/redirect.html' | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-166-BB-01` | Phân hoạch | chữ ký: P2 | Không có | request không có url hoặc url='tampered' | HttpResponseBadRequest (400, 'Invalid parameter') | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-02` | Phân hoạch | chữ ký: P1; scheme: P3 | url = Signer(salt='safe-redirect').sign('javascript:alert(1)') | GET ?url=<signed> | HttpResponseBadRequest (400, 'Invalid parameter') | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-03` | Phân hoạch | chữ ký: P1; scheme: P1; referer: P1 | url = sign('https://example.com/path'), Referer: http://testserver/page | GET ?url=<signed> với same-site referer | HttpResponseRedirect('https://example.com/path') (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-04` | Phân hoạch | chữ ký: P1; scheme: P1; referer: P2 | url = sign('https://example.com/path'), không có Referer | GET ?url=<signed> không có referer | Render 'common/redirect.html' với hostname='example.com', host='<strong>example.com</strong>', url='https://example.com/path' | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-05` | Phân hoạch | chữ ký: P1; scheme: P2; referer: P1 | url = sign('/relative/path'), Referer: http://testserver/page | GET ?url=<signed> với URL không có scheme và same-site referer | HttpResponseRedirect('/relative/path') (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-06` | Phân hoạch | chữ ký: P1; scheme: P1 (chữ hoa HTTPS); referer: P2 | url = sign('HTTPS://example.org'), Referer: https://evil.com/ | GET ?url=<signed> với cross-site referer | Render 'common/redirect.html' với hostname='example.org', url='HTTPS://example.org' | Đúng như kết quả mong đợi | **Pass** |
