# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-166` (`redirect_view`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/redirect.py`

Dưới đây là đặc tả Input / Output của unit `redirect_view` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-166 `redirect_view`
`common/views/redirect.py:31-51` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.GET["url"]` | tham số `request` | `str` (đã ký bằng `Signer(salt="safe-redirect")`) | chữ ký hợp lệ với scheme ∈ `{http, https, ftp, ftps}` hoặc rỗng (URL tương đối); chữ ký hợp lệ nhưng scheme bị chặn (`javascript`, `data`, ...); thiếu hoặc chữ ký không hợp lệ (`BadSignature`) |
| `request.headers["referer"]` | tham số `request` | `str \| None` | cùng `scheme` và `host` với `request` (same-site); khác site / thiếu / URL không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `url` thiếu hoặc sai chữ ký (`BadSignature`) | `HttpResponseBadRequest("Invalid parameter")` (HTTP 400) |
| `url` có scheme khác rỗng và không thuộc `("http", "https", "ftp", "ftps")` | `HttpResponseBadRequest("Invalid parameter")` (HTTP 400) |
| `url` hợp lệ và referer không cùng site (`_is_samesite_referer(request)` là `False`) | Render template `"common/redirect.html"` với context `{"hostname": hostname, "host": format_html("<strong>{}</strong>", hostname), "url": url}` |
| `url` hợp lệ và referer cùng site (`_is_samesite_referer(request)` là `True`) | `HttpResponseRedirect(url)` (HTTP 302 tới `url`) |
