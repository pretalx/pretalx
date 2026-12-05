"""V2-115 (assert_rendered) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: subject, text, text_html (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U189 (assert_rendered) — Bộ test Phân hoạch
import pytest
from django.utils.safestring import mark_safe
from pretalx.common.exceptions import SendMailException
from pretalx.common.text.formatting import FormattedString
from pretalx.mail.domain.recipient import Recipient
from pretalx.mail.domain.render import (
    assert_rendered,
    render_template_to_mail,
    render_to_mail,
)
from pretalx.mail.models import MailTemplate
from tests.factories import EventFactory, MailTemplateFactory, SpeakerFactory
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


F = FormattedString


@pytest.mark.parametrize(
    "subject, text, html",
    [(F("S"), F("T"), None), (mark_safe("S"), F("T"), mark_safe("<p>T</p>"))],
    ids=["U189-BB-01", "U189-BB-02"],
)
def test_assert_rendered_ok(subject, text, html):
    assert assert_rendered(subject, text, html) is None


@pytest.mark.parametrize(
    "subject, text, html, message",
    [
        ("S", F("T"), None, "Mail subject must be a FormattedString or SafeString, got str."),
        (None, F("T"), None, "Mail subject must be a FormattedString or SafeString, got NoneType."),
        (F("S"), "T", None, "Mail text must be a FormattedString or SafeString, got str."),
        (F("S"), F("T"), "<p>", "Mail text_html must be a FormattedString or SafeString or None, got str."),
    ],
    ids=["U189-BB-03", "U189-BB-04", "U189-BB-05", "U189-BB-06"],
)
def test_assert_rendered_error(subject, text, html, message):
    with pytest.raises(TypeError) as exc:
        assert_rendered(subject, text, html)
    assert str(exc.value) == message
