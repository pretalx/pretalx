# Bộ kiểm thử Hộp đen hợp nhất — V2-166 (`redirect_view`)

- **File nguồn:** `src/pretalx/common/views/redirect.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_166_redirect_view.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.GET['url'] (chữ ký)`, `scheme của URL sau giải ký`, `request.headers['referer']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.GET['url'] (chữ ký)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi ký hợp lệ bằng Signer(salt='safe-redirect') | P2: thiếu tham số url hoặc chữ ký sai (BadSignature) → HTTP 400 | không có biên số – chỉ phân hoạch |
| `scheme của URL sau giải ký` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thuộc ('http', 'https', 'ftp', 'ftps') (không phân biệt hoa/thường); P2: không có scheme (URL tương đối như /events/) | P3: scheme khác (javascript, data, mailto, ...) → HTTP 400 | không có biên số – chỉ phân hoạch |
| `request.headers['referer']` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: cùng scheme & host với request → HttpResponseRedirect(url); P2: thiếu hoặc khác site → render 'common/redirect.html' | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-166-BB-01` | Phân hoạch | chữ ký: P2 | Không có | request không có url hoặc url='tampered' | HttpResponseBadRequest (400, 'Invalid parameter') | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-02` | Phân hoạch | chữ ký: P1; scheme: P3 | url = Signer(salt='safe-redirect').sign('javascript:alert(1)') | GET ?url=<signed> | HttpResponseBadRequest (400, 'Invalid parameter') | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-03` | Phân hoạch | chữ ký: P1; scheme: P1; referer: P1 | url = sign('https://example.com/path'), Referer: http://testserver/page | GET ?url=<signed> với same-site referer | HttpResponseRedirect('https://example.com/path') (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-04` | Phân hoạch | chữ ký: P1; scheme: P1; referer: P2 | url = sign('https://example.com/path'), không có Referer | GET ?url=<signed> không có referer | Render 'common/redirect.html' với hostname='example.com', host='<strong>example.com</strong>', url='https://example.com/path' | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-05` | Phân hoạch | chữ ký: P1; scheme: P2; referer: P1 | url = sign('/relative/path'), Referer: http://testserver/page | GET ?url=<signed> với URL không có scheme và same-site referer | HttpResponseRedirect('/relative/path') (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-166-BB-06` | Phân hoạch | chữ ký: P1; scheme: P1 (chữ hoa HTTPS); referer: P2 | url = sign('HTTPS://example.org'), Referer: https://evil.com/ | GET ?url=<signed> với cross-site referer | Render 'common/redirect.html' với hostname='example.org', url='HTTPS://example.org' | Đúng như kết quả mong đợi | **Pass** |
