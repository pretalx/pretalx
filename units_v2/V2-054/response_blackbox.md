# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-054` (`SessionMiddleware.process_response`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/middleware/domains.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_054_SessionMiddleware_process_response.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã trạng thái phản hồi (response.status_code) | Số nguyên (bước nhảy 1) | 200 | 499, 500, 501 (mốc 500) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Phiên của request (request.session), Cookie phiên trong request, Trạng thái phiên rỗng (is_empty), Phiên đã truy cập (accessed), Phiên đã chỉnh sửa (modified), Cấu hình lưu mỗi request (SESSION_SAVE_EVERY_REQUEST), Hết hạn khi đóng trình duyệt, Kết quả lưu phiên (session.save), Giao thức request (scheme), Tên miền request (host).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Phiên của request (request.session) | P1: có phiên hợp lệ | P2: không có thuộc tính session (AttributeError) |
| Cookie phiên trong request | P1: có cookie SESSION_COOKIE_NAME; P2: không có cookie | — |
| Trạng thái phiên rỗng (is_empty) | P1: rỗng (True); P2: không rỗng (False) | — |
| Phiên đã truy cập (session.accessed) | P1: True (thêm Vary: Cookie); P2: False | — |
| Phiên đã chỉnh sửa (session.modified) | P1: True; P2: False | — |
| Cấu hình lưu mỗi request (SESSION_SAVE_EVERY_REQUEST) | P1: True; P2: False | — |
| Hết hạn khi đóng trình duyệt (get_expire_at_browser_close) | P1: False (đặt max_age và expires); P2: True (cookie phiên) | — |
| Mã trạng thái phản hồi (response.status_code) | P1: khác 500 (lưu phiên); P2: bằng 500 (bỏ qua lưu) | — |
| Kết quả lưu phiên (session.save) | P1: lưu thành công; P2: gặp UpdateError rồi gọi create() | — |
| Giao thức request (request.scheme) | P1: https (secure=True); P2: http (secure=False) | — |
| Tên miền request (request.host) | P1: không có dấu chấm (domain=None); P2: trùng tên miền mặc định (dùng SESSION_COOKIE_DOMAIN); P3: tên miền tùy chỉnh (domain=None) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-054-BB-01` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P1; modified: P1; SAVE_EVERY_REQUEST: P2; expire_at_browser_close: P1; status_code: P1; session.save: P1; scheme: P1; host: P2 | session có dữ liệu, accessed=True, modified=True, get_expiry_age()=1209600, expire_at_browser_close=False; request https, Host = SITE_NETLOC (pretalx.example.com) | response=HttpResponse(status=200) | Header Vary chứa 'Cookie'; session.save() được gọi; Set-Cookie pretalx_session=<session_key>; Max-Age=1209600; có Expires; Secure; Domain=SESSION_COOKIE_DOMAIN; SameSite=SESSION_COOKIE_SAMESITE | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-02` | Phân hoạch | request.session: P1; cookie phiên: P2; is_empty: P1; accessed: P2; modified: P2; SAVE_EVERY_REQUEST: P2 | không có cookie pretalx_session; session rỗng, accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=False | response 200 | Response không có Set-Cookie và không có header Vary; session.save không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-03` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P2; modified: P2; SAVE_EVERY_REQUEST: P1; expire_at_browser_close: P2; status_code: P1; session.save: P2; scheme: P2; host: P1 | session không rỗng (có session_key, chưa load) accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=True, set_expiry(0) (expire_at_browser_close=True); mock session.save ném UpdateError; request http, Host 'localhost' | response 200 | Không thêm Vary; session.create() được gọi sau UpdateError; Set-Cookie pretalx_session=<session_key mới>, không có Max-Age và Expires (cookie phiên), không có cờ Secure, không có thuộc tính Domain | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-04` | Phân hoạch | request.session: P1; cookie phiên: P1; is_empty: P1 | request.COOKIES={'pretalx_session':'abc'}; session rỗng | response 200 | response.cookies['pretalx_session'] bị xoá (max-age=0, expires 1970); trả về ngay, không có Vary: Cookie, session.save không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-05` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P1; modified: P1; expire_at_browser_close: P1; status_code: P1; session.save: P1; scheme: P1; host: P3 | Host 'talks.custom.org' (khác SITE_NETLOC); SESSION_COOKIE_DOMAIN='.example.com'; session có dữ liệu, accessed=True, modified=True; request https | response 200 | session.save() được gọi; Set-Cookie pretalx_session có Secure nhưng KHÔNG có thuộc tính Domain (get_cookie_domain trả None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-06` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P1; modified: P1; status_code: P2 | session có dữ liệu, accessed=True, modified=True | response status=500 | Header Vary chứa 'Cookie'; session.save() KHÔNG được gọi; không có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-07` | Phân hoạch | request.session: P2 | request không có thuộc tính session (bỏ qua SessionMiddleware.process_request) | response=HttpResponse(status=200) | Trả về chính response, không có Set-Cookie, không thêm Vary | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-08` | Biên | response.status_code = 500 | session có dữ liệu, modified=True | response status=500 | session.save() KHÔNG được gọi; không có Set-Cookie; (Vary: Cookie nếu accessed) | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-09` | Cận biên | response.status_code = 499 | session có dữ liệu, modified=True | response status=499 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-10` | Cận biên | response.status_code = 501 | session có dữ liệu, modified=True | response status=501 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_054_SessionMiddleware_process_response.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_054_SessionMiddleware_process_response.py
"""V2-054 (SessionMiddleware.process_response) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): response.status_code
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.session, cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng, session.accessed, session.modified / SESSION_SAVE_EVERY_REQUEST, get_expire_at_browser_close(), session.save(), request.scheme, request.host (cookie domain)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock
import pytest
from django.conf import settings
from django.contrib.sessions.backends.base import UpdateError
from django.http import HttpResponse
from django.test import RequestFactory, override_settings
from pretalx.common.middleware.domains import SessionMiddleware

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()

def _make_session(
    *,
    empty=False,
    accessed=True,
    modified=True,
    expire_at_browser_close=False,
    expiry_age=1209600,
    session_key="sess123",
):
    session = MagicMock()
    session.accessed = accessed
    session.modified = modified
    session.is_empty.return_value = empty
    session.get_expire_at_browser_close.return_value = expire_at_browser_close
    session.get_expiry_age.return_value = expiry_age
    session.session_key = session_key
    return session

@override_settings(
    SITE_NETLOC="pretalx.example.com",
    SESSION_COOKIE_NAME="pretalx_session",
    SESSION_COOKIE_DOMAIN=".example.com",
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_SAVE_EVERY_REQUEST=False,
)
def test_V2_054_BB_01():
    request = _rf.get("/", secure=True)
    request.host = "pretalx.example.com"
    request.session = _make_session()
    mw = SessionMiddleware(lambda r: HttpResponse())
    response = mw.process_response(request, HttpResponse(status=200))
    assert "Cookie" in response.get("Vary", "")
    request.session.save.assert_called_once()
    cookie = response.cookies["pretalx_session"]
    assert cookie.value == "sess123"
    assert cookie["max-age"] == 1209600
    assert cookie["expires"]
    assert cookie["secure"] is True
    assert cookie["domain"] == ".example.com"
    assert cookie["samesite"] == "Lax"

@override_settings(SESSION_COOKIE_NAME="pretalx_session", SESSION_SAVE_EVERY_REQUEST=False)
def test_V2_054_BB_02():
    request = _rf.get("/")
    request.host = "pretalx.example.com"
    request.session = _make_session(empty=True, accessed=False, modified=False)
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    assert "pretalx_session" not in response.cookies
    assert "Vary" not in response
    request.session.save.assert_not_called()

@override_settings(
    SITE_NETLOC="pretalx.example.com",
    SESSION_COOKIE_NAME="pretalx_session",
    SESSION_COOKIE_DOMAIN=".example.com",
    SESSION_SAVE_EVERY_REQUEST=True,
)
def test_V2_054_BB_03():
    request = _rf.get("/")
    request.host = "localhost"
    session = _make_session(
        empty=False, accessed=False, modified=False, expire_at_browser_close=True
    )
    session.save.side_effect = UpdateError()
    session.create.side_effect = lambda: setattr(session, "session_key", "new_sess")
    request.session = session
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    assert "Vary" not in response
    session.create.assert_called_once()
    cookie = response.cookies["pretalx_session"]
    assert cookie.value == "new_sess"
    assert cookie["max-age"] == ""
    assert cookie["expires"] == ""
    assert cookie["secure"] == ""
    assert cookie["domain"] == ""

@override_settings(SESSION_COOKIE_NAME="pretalx_session")
def test_V2_054_BB_04():
    request = _rf.get("/")
    request.COOKIES["pretalx_session"] = "abc"
    request.session = _make_session(empty=True, accessed=True, modified=True)
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    cookie = response.cookies["pretalx_session"]
    assert cookie["max-age"] == 0
    assert "1970" in cookie["expires"]
    assert "Vary" not in response
    request.session.save.assert_not_called()

@override_settings(
    SITE_NETLOC="pretalx.example.com",
    SESSION_COOKIE_NAME="pretalx_session",
    SESSION_COOKIE_DOMAIN=".example.com",
)
def test_V2_054_BB_05():
    request = _rf.get("/", secure=True)
    request.host = "talks.custom.org"
    request.session = _make_session()
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=200)
    )
    request.session.save.assert_called_once()
    cookie = response.cookies["pretalx_session"]
    assert cookie["secure"] is True
    assert cookie["domain"] == ""

@override_settings(SESSION_COOKIE_NAME="pretalx_session")
def test_V2_054_BB_06():
    request = _rf.get("/")
    request.host = "pretalx.example.com"
    request.session = _make_session()
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=500)
    )
    assert "Cookie" in response.get("Vary", "")
    request.session.save.assert_not_called()
    assert "pretalx_session" not in response.cookies

def test_V2_054_BB_07():
    request = _rf.get("/")
    orig = HttpResponse(status=200)
    response = SessionMiddleware(lambda r: orig).process_response(request, orig)
    assert response is orig
    assert not response.cookies
    assert "Vary" not in response

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('status_code, should_save', [(500, False), (499, True), (501, True)], ids=['V2-054-BB-08', 'V2-054-BB-09', 'V2-054-BB-10'])
@override_settings(SESSION_COOKIE_NAME="pretalx_session", SITE_NETLOC="pretalx.example.com")
def test_process_response_status_boundaries(status_code, should_save):
    request = _rf.get("/")
    request.host = "pretalx.example.com"
    request.session = _make_session(accessed=True, modified=True)
    response = SessionMiddleware(lambda r: HttpResponse()).process_response(
        request, HttpResponse(status=status_code)
    )
    if should_save:
        request.session.save.assert_called_once()
        assert settings.SESSION_COOKIE_NAME in response.cookies
    else:
        request.session.save.assert_not_called()
        assert settings.SESSION_COOKIE_NAME not in response.cookies
```
