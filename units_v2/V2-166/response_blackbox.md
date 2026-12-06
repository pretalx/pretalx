# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-166` (`redirect_view`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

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

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_166_redirect_view.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_166_redirect_view.py
"""V2-166 (redirect_view) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.GET['url'] (chữ ký), scheme của URL sau giải ký, request.headers['referer']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.core import signing

from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect

from django.test import RequestFactory

from pretalx.common.views import redirect as redirect_mod

from pretalx.common.views.redirect import redirect_view

pytestmark = pytest.mark.unit

def _sign(url):
    return signing.Signer(salt="safe-redirect").sign(url)

def test_V2_166_BB_01():
    rf = RequestFactory()
    req = rf.get("/redirect/", {"url": "tampered"})
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Invalid parameter"

def test_V2_166_BB_02():
    rf = RequestFactory()
    req = rf.get("/redirect/", {"url": _sign("javascript:alert(1)")})
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Invalid parameter"

def test_V2_166_BB_03():
    rf = RequestFactory()
    req = rf.get(
        "/redirect/",
        {"url": _sign("https://example.com/path")},
        HTTP_REFERER="http://testserver/page",
    )
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseRedirect)
    assert resp.status_code == 302
    assert resp["Location"] == "https://example.com/path"

def test_V2_166_BB_04(monkeypatch):
    captured = {}

    def fake_render(request, template, context):
        captured["template"] = template
        captured["context"] = context
        return HttpResponse("rendered")

    monkeypatch.setattr(redirect_mod, "render", fake_render)
    rf = RequestFactory()
    req = rf.get("/redirect/", {"url": _sign("https://example.com/path")})
    resp = redirect_view(req)
    assert resp.status_code == 200
    assert captured["template"] == "common/redirect.html"
    assert captured["context"]["hostname"] == "example.com"
    assert str(captured["context"]["host"]) == "<strong>example.com</strong>"
    assert captured["context"]["url"] == "https://example.com/path"

def test_V2_166_BB_05():
    rf = RequestFactory()
    req = rf.get(
        "/redirect/",
        {"url": _sign("/relative/path")},
        HTTP_REFERER="http://testserver/page",
    )
    resp = redirect_view(req)
    assert isinstance(resp, HttpResponseRedirect)
    assert resp["Location"] == "/relative/path"

def test_V2_166_BB_06(monkeypatch):
    captured = {}

    def fake_render(request, template, context):
        captured["template"] = template
        captured["context"] = context
        return HttpResponse("rendered")

    monkeypatch.setattr(redirect_mod, "render", fake_render)
    rf = RequestFactory()
    req = rf.get(
        "/redirect/",
        {"url": _sign("HTTPS://example.org")},
        HTTP_REFERER="https://evil.com/",
    )
    resp = redirect_view(req)
    assert resp.status_code == 200
    assert captured["template"] == "common/redirect.html"
    assert captured["context"]["hostname"] == "example.org"
    assert captured["context"]["url"] == "HTTPS://example.org"
```
