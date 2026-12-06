# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-179` (`MailDelete.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_179_MailDelete_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng thư cần xóa (self.queryset) | Số lượng phần tử (bước nhảy 1) | 3 thư | 0 (không thể < 0, báo lỗi), 1 (số ít), 2 (số nhiều) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đường dẫn quay lại (self.action_back_url), Người thực hiện (self.request.user), Yêu cầu HTTP (request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng thư cần xóa (self.queryset) | P1: Rỗng (0 thư → báo lỗi, không xóa); P2: Đúng 1 thư (thông báo số ít); P3: Từ 2 thư trở lên (thông báo số nhiều) | — |
| Đường dẫn quay lại (self.action_back_url) | P1: Chuỗi URL chuyển hướng hợp lệ sau khi xử lý | — |
| Người thực hiện (self.request.user) | P1: Tài khoản người dùng hợp lệ để ghi nhật ký xóa | — |
| Yêu cầu HTTP (request) | P1: Đối tượng yêu cầu HTTP hợp lệ để gắn thông báo | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-179-BB-01` | Phân hoạch yếu | self.queryset: P1 (rỗng) | self.action_back_url="/orga/mails/" | self.queryset=[] | Gọi messages.error đúng thông điệp; không gọi messages.success; trả về redirect 302 đến "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-02` | Phân hoạch yếu | self.queryset: P2 (1 mail) | self.action_back_url="/orga/mails/", user=u1 | self.queryset=[m1] | m1.log_action("pretalx.mail.delete", person=u1, orga=True), m1.delete(), messages.success với "The email has been discarded.", redirect "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-03` | Phân hoạch yếu | self.queryset: P3 (nhiều mail) | self.action_back_url="/orga/mails/", user=u1 | self.queryset=[m1, m2, m3] | Cả 3 mail gọi log_action và delete(); messages.success với "3 emails have been discarded."; redirect "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-04` | Biên | mail_count == 0 (min=0, rỗng) | self.action_back_url="/back/" | self.queryset=[] | messages.error, không gọi messages.success, redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-05` | Cận biên | mail_count == 1 (min+1, biên số ít) | self.action_back_url="/back/" | self.queryset=[m1] | Xóa 1 mail, messages.success(..., "The email has been discarded."), redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-06` | Cận biên | mail_count == 2 (min+2, biên số nhiều) | self.action_back_url="/back/" | self.queryset=[m1, m2] | Xóa 2 mail, messages.success(..., "2 emails have been discarded."), redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_179_MailDelete_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_179_MailDelete_post.py
"""V2-179 (MailDelete.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `self.queryset` (số lượng mail `mail_count`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action_back_url
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.views import mails as mails_view
from pretalx.orga.views.mails import MailDelete

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_mail():
    return SimpleNamespace(log_action=MagicMock(), delete=MagicMock())

def _setup(monkeypatch, mail_list, back_url="/orga/mails/"):
    err_mock = MagicMock()
    suc_mock = MagicMock()
    monkeypatch.setattr(mails_view.messages, "error", err_mock)
    monkeypatch.setattr(mails_view.messages, "success", suc_mock)
    user = SimpleNamespace(pk=1)
    request = SimpleNamespace(user=user)
    view = SimpleNamespace(queryset=mail_list, action_back_url=back_url, request=request)
    return view, request, user, err_mock, suc_mock

def test_V2_179_BB_01_empty_queryset_shows_error_and_redirects(monkeypatch):
    view, request, _, err_mock, suc_mock = _setup(monkeypatch, [])

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/mails/"
    err_mock.assert_called_once()
    assert "does not exist" in str(err_mock.call_args[0][1])
    suc_mock.assert_not_called()

def test_V2_179_BB_02_single_mail_deletes_and_shows_singular_success(monkeypatch):
    m1 = _make_mail()
    view, request, user, err_mock, suc_mock = _setup(monkeypatch, [m1])

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/mails/"
    m1.log_action.assert_called_once_with("pretalx.mail.delete", person=user, orga=True)
    m1.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")

def test_V2_179_BB_03_multiple_mails_delete_all_and_show_plural_success(monkeypatch):
    m1, m2, m3 = _make_mail(), _make_mail(), _make_mail()
    view, request, user, err_mock, suc_mock = _setup(monkeypatch, [m1, m2, m3])

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/mails/"
    for m in (m1, m2, m3):
        m.log_action.assert_called_once_with("pretalx.mail.delete", person=user, orga=True)
        m.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "3 emails have been discarded.")

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch, count):
    err_mock = MagicMock()
    suc_mock = MagicMock()
    monkeypatch.setattr(mails_view.messages, "error", err_mock)
    monkeypatch.setattr(mails_view.messages, "success", suc_mock)
    mail_list = [SimpleNamespace(log_action=MagicMock(), delete=MagicMock()) for _ in range(count)]
    request = SimpleNamespace(user=SimpleNamespace(pk=1))
    view = SimpleNamespace(queryset=mail_list, action_back_url="/back/", request=request)
    return view, request, mail_list, err_mock, suc_mock

def test_V2_179_BB_04_boundary_zero_mails(monkeypatch):
    view, request, _, err_mock, suc_mock = _setup_bva(monkeypatch, 0)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    err_mock.assert_called_once()
    suc_mock.assert_not_called()

def test_V2_179_BB_05_near_boundary_one_mail(monkeypatch):
    view, request, mail_list, err_mock, suc_mock = _setup_bva(monkeypatch, 1)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    mail_list[0].delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")

def test_V2_179_BB_06_near_boundary_two_mails(monkeypatch):
    view, request, mail_list, err_mock, suc_mock = _setup_bva(monkeypatch, 2)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/back/"
    for m in mail_list:
        m.delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "2 emails have been discarded.")
```
