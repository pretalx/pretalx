"""V2-081 (resolve_envelope) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): reply_to (tham số)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, smtp_use_custom, mail_settings['mail_from'], mail_settings['reply_to'], event.email
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from smtplib import SMTPException
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import smtp
from pretalx.mail.domain.smtp import (
    deliver_payload,
    filter_recipients,
    mail_backend_for_event,
    resolve_envelope,
)
from pretalx.mail.smtp import CustomSMTPBackend
from tests.factories import EventFactory, OrganiserFactory, UserFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.fixture
def organiser(db):
    return OrganiserFactory()

@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")

@pytest.fixture
def user(db):
    return UserFactory()

SMTP_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

@pytest.fixture(autouse=True)
def _mail_settings(settings):
    settings.DEBUG = False
    settings.MAILERS = {"default": {"BACKEND": SMTP_BACKEND}}
    settings.MAIL_FROM = "noreply@pretalx.org"

def make_event(**mail_settings):
    base = {
        "smtp_use_custom": False, "smtp_host": "smtp.x.org", "smtp_port": 587,
        "smtp_username": "u", "smtp_password": "p", "smtp_use_tls": True,
        "smtp_use_ssl": False, "mail_from": "", "reply_to": "",
    }
    base.update(mail_settings)
    return SimpleNamespace(name="Conf", email="orga@conf.org", mail_settings=base)

@pytest.fixture
def mailers(mocker):
    return mocker.patch.object(smtp, "mailers")

PAYLOAD = {"subject": "S", "body": "B", "html": None}

def test_U078_BB_01(mailers):
    assert resolve_envelope(None, "a@x.org,b@y.org") == (
        "pretalx <noreply@pretalx.org>", ["a@x.org", "b@y.org"], mailers.default,
    )

def test_U078_BB_02(mailers):
    sender, reply_to, backend = resolve_envelope(make_event(), None)
    assert sender == "Conf <noreply@pretalx.org>"
    assert reply_to == ["Conf <orga@conf.org>"]
    assert backend is mailers.default

def test_U078_BB_03():
    event = make_event(smtp_use_custom=True, mail_from="Team <team@conf.org>", reply_to="help@conf.org")
    sender, reply_to, backend = resolve_envelope(event, ["x@y.org"])
    assert sender == "Conf <team@conf.org>"
    assert reply_to == ["x@y.org"]
    assert isinstance(backend, CustomSMTPBackend)

def test_U078_BB_04():
    event = make_event(smtp_use_custom=True, mail_from="", reply_to="help@conf.org")
    sender, reply_to, backend = resolve_envelope(event, "")
    assert sender == "Conf <noreply@pretalx.org>"
    assert reply_to == ["Conf <help@conf.org>"]
    assert isinstance(backend, CustomSMTPBackend)

@pytest.mark.xfail(reason="NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>'", strict=True)
def test_U078_BB_05(mailers):
    event = make_event()
    event.email = ""
    assert resolve_envelope(event, None)[1] == []

@pytest.mark.xfail(reason="NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']", strict=True)
def test_U078_BB_06():
    event = make_event(smtp_use_custom=True, mail_from="team@conf.org", reply_to="")
    assert resolve_envelope(event, None)[1] == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_U078_BB_07(mailers):
    assert resolve_envelope(None, None)[1] == []

def test_U078_BB_08(mailers):
    assert resolve_envelope(make_event(), "a@x.org,,b@y.org")[1] == ["a@x.org", "b@y.org"]

def test_U078_BB_09(mailers):
    assert resolve_envelope(None, ["a@x.org"])[1] == ["a@x.org"]
