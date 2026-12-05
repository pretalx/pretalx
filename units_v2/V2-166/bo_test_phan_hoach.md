# V2-166 · `redirect_view` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/redirect.py` (dòng 31–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_166_redirect_view.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.GET["url"]` (chữ ký) | P1: chuỗi ký hợp lệ bằng `Signer(salt="safe-redirect")` | P2: thiếu tham số `url` hoặc chữ ký sai (`BadSignature`) → HTTP 400 | không có biên số – chỉ phân hoạch |
| scheme của URL sau giải ký | P1: thuộc `("http", "https", "ftp", "ftps")` (không phân biệt hoa/thường); P2: không có scheme (URL tương đối như `/events/`) | P3: scheme khác (`javascript`, `data`, `mailto`, ...) → HTTP 400 | không có biên số – chỉ phân hoạch |
| `request.headers["referer"]` | P1: cùng scheme & host với `request` → `HttpResponseRedirect(url)`; P2: thiếu hoặc khác site → render `"common/redirect.html"` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-166-BB-01 | chữ ký: P2 | Không có | `request` không có `url` hoặc `url="tampered"` | `HttpResponseBadRequest` (400, `"Invalid parameter"`) | Đúng như kết quả mong đợi | Pass |
| V2-166-BB-02 | chữ ký: P1; scheme: P3 | `url = Signer(salt="safe-redirect").sign("javascript:alert(1)")` | `GET ?url=<signed>` | `HttpResponseBadRequest` (400, `"Invalid parameter"`) | Đúng như kết quả mong đợi | Pass |
| V2-166-BB-03 | chữ ký: P1; scheme: P1; referer: P1 | `url = sign("https://example.com/path")`, `Referer: http://testserver/page` | `GET ?url=<signed>` với same-site referer | `HttpResponseRedirect("https://example.com/path")` (302) | Đúng như kết quả mong đợi | Pass |
| V2-166-BB-04 | chữ ký: P1; scheme: P1; referer: P2 | `url = sign("https://example.com/path")`, không có `Referer` | `GET ?url=<signed>` không có referer | Render `"common/redirect.html"` với `hostname="example.com"`, `host="<strong>example.com</strong>"`, `url="https://example.com/path"` | Đúng như kết quả mong đợi | Pass |
| V2-166-BB-05 | chữ ký: P1; scheme: P2; referer: P1 | `url = sign("/relative/path")`, `Referer: http://testserver/page` | `GET ?url=<signed>` với URL không có scheme và same-site referer | `HttpResponseRedirect("/relative/path")` (302) | Đúng như kết quả mong đợi | Pass |
| V2-166-BB-06 | chữ ký: P1; scheme: P1 (chữ hoa `HTTPS`); referer: P2 | `url = sign("HTTPS://example.org")`, `Referer: https://evil.com/` | `GET ?url=<signed>` với cross-site referer | Render `"common/redirect.html"` với `hostname="example.org"`, `url="HTTPS://example.org"` | Đúng như kết quả mong đợi | Pass |
