# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-321` (`TestMailView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_321_TestMailView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số email quản trị (settings.ADMINS) | Số lượng phần tử (bước nhảy 1) | 3 email | 0 email (rỗng, không thể < 0); 1 email; 2 email |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả gửi thư (task_send_transient).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số email quản trị (settings.ADMINS) | P2: có ít nhất 1 email (>= 1 email) | P1: danh sách rỗng (0 email) |
| Kết quả gửi thư (task_send_transient) | P1: gửi thành công | P2: lỗi kết nối hệ thống (OSError); P3: lỗi giao thức thư (SMTPException); P4: lỗi không mong đợi khác |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-321-BB-01` | Phân hoạch | len(settings.ADMINS): P2; kết quả task_send_transient: P1 | ADMINS=['a@x.org','b@x.org','c@x.org']; task mock thành công; user admin | POST /orga/admin/ test mail | task_send_transient.apply gọi với to=['a@x.org','b@x.org','c@x.org'], subject 'pretalx test email', html=None; messages.success 'Test email sent successfully to: a@x.org, b@x.org, c@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-02` | Phân hoạch | len(settings.ADMINS): P1 | settings.ADMINS=[]; user admin | POST /orga/admin/ test mail | messages.error 'No administrator email addresses are configured. ...'; redirect 302 tới orga:admin.dashboard; không gọi task_send_transient.apply | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-03` | Phân hoạch | kết quả task_send_transient: P2 | ADMINS=['a@x.org']; apply ném ConnectionRefusedError('refused') | POST | messages.error 'Failed to send test email: refused'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-04` | Phân hoạch | kết quả task_send_transient: P3 | ADMINS=['a@x.org']; apply ném SMTPException('auth failed') | POST | messages.error 'Failed to send test email: auth failed'; redirect admin.dashboard; không có success | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-05` | Phân hoạch | kết quả task_send_transient: P4 | ADMINS=['a@x.org']; apply ném ValueError('x') | POST | Exception lan ra ngoài (HTTP 500), không bắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-06` | Biên | ADMINS: 1 | ADMINS=['a@x.org']; task mock thành công | POST | task_send_transient.apply gọi với to=['a@x.org']; messages.success 'Test email sent successfully to: a@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-07` | Cận biên | ADMINS: 2 | ADMINS=['a@x.org','b@x.org']; task thành công | POST | messages.success '... to: a@x.org, b@x.org' | Đúng như kết quả mong đợi | **Pass** |
| `V2-321-BB-08` | Biên | ADMINS: 0 (rỗng, không thể < 0) | settings.ADMINS=[]; task mock thành công | POST | messages.error 'No administrator email addresses are configured. ...'; không gọi task_send_transient.apply; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_321_TestMailView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_321_TestMailView_post.py
"""V2-321 (TestMailView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): len(settings.ADMINS)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kết quả task_send_transient
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import smtplib
from types import SimpleNamespace

import pytest
from django.test import RequestFactory
from django.urls import reverse

from pretalx.orga.views import admin as admin_views

MOD = "pretalx.orga.views.admin"

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.fixture
def mail_mocks(mocker):
    return mocker.patch(f"{MOD}.task_send_transient"), mocker.patch(f"{MOD}.messages")


def _post(settings, admins):
    settings.ADMINS = admins
    request = RequestFactory().post("/orga/admin/test_mail/")
    request.user = SimpleNamespace(is_administrator=True)
    return admin_views.TestMailView().post(request)


@pytest.mark.parametrize(
    "admins",
    [["a@x.org", "b@x.org", "c@x.org"]],
    ids=["V2-321-BB-01"],
)
def test_test_mail_success(settings, mail_mocks, admins):
    task, messages = mail_mocks
    response = _post(settings, admins)
    kwargs = task.apply.call_args.kwargs["kwargs"]
    assert kwargs["to"] == admins
    assert kwargs["subject"] == "pretalx test email"
    assert kwargs["html"] is None
    msg = messages.success.call_args.args[1]
    assert msg == "Test email sent successfully to: " + ", ".join(admins)
    assert response.url == reverse("orga:admin.dashboard")


def test_V2_321_BB_02(settings, mail_mocks):
    task, messages = mail_mocks
    response = _post(settings, [])
    assert str(messages.error.call_args.args[1]).startswith(
        "No administrator email addresses are configured."
    )
    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    task.apply.assert_not_called()


@pytest.mark.parametrize(
    "exc, text",
    [
        (ConnectionRefusedError("refused"), "refused"),
        (smtplib.SMTPException("auth failed"), "auth failed"),
    ],
    ids=["V2-321-BB-03", "V2-321-BB-04"],
)
def test_test_mail_failure(settings, mail_mocks, exc, text):
    task, messages = mail_mocks
    task.apply.side_effect = exc
    response = _post(settings, ["a@x.org"])
    assert messages.error.call_args.args[1] == f"Failed to send test email: {text}"
    messages.success.assert_not_called()
    assert response.url == reverse("orga:admin.dashboard")


def test_V2_321_BB_05(settings, mail_mocks):
    task, __ = mail_mocks
    task.apply.side_effect = ValueError("x")
    with pytest.raises(ValueError, match="x"):
        _post(settings, ["a@x.org"])


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "admins",
    [["a@x.org"], ["a@x.org", "b@x.org"]],
    ids=["V2-321-BB-06", "V2-321-BB-07"],
)
def test_test_mail_success_bva(settings, mail_mocks, admins):
    task, messages = mail_mocks
    response = _post(settings, admins)
    kwargs = task.apply.call_args.kwargs["kwargs"]
    assert kwargs["to"] == admins
    assert kwargs["subject"] == "pretalx test email"
    assert kwargs["html"] is None
    msg = messages.success.call_args.args[1]
    assert msg == "Test email sent successfully to: " + ", ".join(admins)
    assert response.url == reverse("orga:admin.dashboard")


def test_U287_BB_08_boundary_zero_admins(settings, mail_mocks):
    task, messages = mail_mocks
    response = _post(settings, [])
    assert str(messages.error.call_args.args[1]).startswith(
        "No administrator email addresses are configured."
    )
    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    task.apply.assert_not_called()
```
