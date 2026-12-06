"""V2-034 (MailSettingsForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): smtp_password
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): smtp_use_custom, smtp_host, mail_from, smtp_use_tls/ssl
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms.config import MailSettingsForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.fixture
def event():
    return SimpleNamespace(
        mail_settings={},
        locales=["en"],
        _meta=SimpleNamespace(
            get_field=lambda path: SimpleNamespace(
                default=dict,
                run_validators=lambda val: None,
            )
        ),
    )


STARS = "*" * 24

VALID = {
    "smtp_use_custom": "on",
    "smtp_host": "smtp.x.org",
    "mail_from": "a@x.org",
    "smtp_use_tls": "on",
}


def make_form(event, stored="old", data=None):
    event.mail_settings = {**(event.mail_settings or {}), "smtp_password": stored}
    return MailSettingsForm(data=data, obj=event, event=event, locales=event.locales)


@pytest.mark.parametrize(
    "data, expected",
    [
        ({**VALID, "smtp_password": STARS}, "old"),
        (
            {
                "smtp_use_custom": "on",
                "smtp_host": "localhost",
                "mail_from": "a@x.org",
                "smtp_username": "u",
                "smtp_password": "",
            },
            "old",
        ),
        ({"smtp_password": ""}, ""),
        (
            {
                "smtp_use_custom": "on",
                "smtp_host": "smtp.x.org",
                "mail_from": "a@x.org",
                "smtp_use_ssl": "on",
                "smtp_password": "newpass",
            },
            "newpass",
        ),
    ],
    ids=["V2-034-BB-01", "V2-034-BB-02", "V2-034-BB-03", "V2-034-BB-04"],
)
def test_clean_valid(event, data, expected):
    form = make_form(event, data=data)
    assert form.is_valid(), form.errors
    assert form.cleaned_data["smtp_password"] == expected


@pytest.mark.parametrize(
    "override, field, message",
    [
        ({"smtp_host": ""}, "smtp_host", None),
        (
            {"mail_from": ""},
            "mail_from",
            "You have to provide a sender address if you use a custom SMTP server.",
        ),
        (
            {"smtp_use_ssl": "on"},
            "smtp_use_tls",
            "You can activate either SSL or STARTTLS security, but not both at the same time.",
        ),
        (
            {"smtp_use_tls": ""},
            "smtp_host",
            "You have to activate either SSL or STARTTLS security if you use a non-local mailserver",
        ),
    ],
    ids=["V2-034-BB-05", "V2-034-BB-06", "V2-034-BB-07", "V2-034-BB-08"],
)
def test_clean_errors(event, override, field, message):
    data = {**VALID, "smtp_password": "newpass", **override}
    form = make_form(event, data={k: v for k, v in data.items() if v != ""})
    assert not form.is_valid()
    if message is None:
        assert form.has_error(field, code="required")
    else:
        assert any(e.startswith(message) for e in form.errors[field])


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "data, expected",
    [
        ({**VALID, "smtp_password": STARS}, "old"),
        ({**VALID, "smtp_password": "*" * 23}, "*" * 23),
        ({**VALID, "smtp_password": "*" * 25}, "*" * 25),
    ],
    ids=["V2-034-BB-09", "V2-034-BB-10", "V2-034-BB-11"],
)
def test_clean_valid_bva(event, data, expected):
    form = make_form(event, data=data)
    assert form.is_valid(), form.errors
    assert form.cleaned_data["smtp_password"] == expected
