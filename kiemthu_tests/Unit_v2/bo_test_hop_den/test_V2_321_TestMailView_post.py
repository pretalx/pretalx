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
