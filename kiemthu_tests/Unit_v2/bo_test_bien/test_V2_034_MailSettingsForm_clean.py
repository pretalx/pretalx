"""V2-034 (MailSettingsForm.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: smtp_password (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U079 (MailSettingsForm.clean) — Bộ test Biên & Cận biên


import pytest


from pretalx.mail.interfaces.forms.config import MailSettingsForm


from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()


@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")


@pytest.fixture
def user(db):
    return UserFactory()


pytestmark = pytest.mark.django_db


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


@pytest.mark.parametrize('data, expected', [({**VALID, 'smtp_password': STARS}, 'old'), ({**VALID, 'smtp_password': '*' * 23}, '*' * 23), ({**VALID, 'smtp_password': '*' * 25}, '*' * 25)], ids=['U079-BB-09', 'U079-BB-10', 'U079-BB-11'])
def test_clean_valid(event, data, expected):
    form = make_form(event, data=data)
    assert form.is_valid(), form.errors
    assert form.cleaned_data["smtp_password"] == expected
