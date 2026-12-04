import pytest

from pretalx.mail.interfaces.forms.queued_mail import MailDetailForm
from pretalx.person.enums import SpeakerProfileOrigin
from tests.factories import EventFactory, QueuedMailFactory, SpeakerFactory

pytestmark = pytest.mark.django_db


@pytest.fixture
def ev():
    return EventFactory()


def bare_speaker(event, email):
    return SpeakerFactory(
        event=event, user=None, email=email, origin=SpeakerProfileOrigin.ORGA
    )


def post(mail, **changes):
    data = {
        "to": mail.to or "",
        "reply_to": mail.reply_to or "",
        "cc": mail.cc or "",
        "bcc": mail.bcc or "",
        "subject": mail.subject,
        "text": mail.text,
    }
    if mail.to_speakers.exists():
        data["to_speakers"] = [s.pk for s in mail.to_speakers.all()]
    data.update(changes)
    form = MailDetailForm(data=data, instance=mail)
    assert form.is_valid(), form.errors
    return form.save()


def with_existing_speaker(mail):
    # MailDetailForm.clean requires a recipient; with to='' the mail
    # needs an existing to_speaker (see SAI_BANG_B.md).
    existing = bare_speaker(mail.event, "keep@x.org")
    mail.to_speakers.add(existing)
    return existing


def test_U097_BB_01(ev):
    mail = QueuedMailFactory(event=ev, text="A", text_html="<p>A</p>", to="a@x.org")
    existing = with_existing_speaker(mail)
    obj = post(mail, text="B", to="")
    assert obj.text == "B" and obj.text_html is None and obj.to == ""
    assert set(obj.to_speakers.all()) == {existing}


def test_U097_BB_02(ev):
    mail = QueuedMailFactory(event=ev, text="A", text_html="<p>A</p>", to="a@x.org")
    obj = post(mail)
    obj.refresh_from_db()
    assert obj.text_html == "<p>A</p>" and obj.to == "a@x.org"
    assert not obj.to_speakers.exists()


def test_U097_BB_03(ev):
    mail = QueuedMailFactory(event=ev, text="A", text_html="<p>A</p>", to="a@x.org")
    speaker = bare_speaker(ev, "s@x.org")
    obj = post(mail, to="s@x.org")
    assert speaker in obj.to_speakers.all()
    assert obj.to == "" and obj.text_html == "<p>A</p>"


def test_U097_BB_04(ev):
    mail = QueuedMailFactory(event=ev, text="A", text_html="<p>A</p>", to="")
    obj = post(mail, text="B", to="other@y.org")
    assert obj.to == "other@y.org" and obj.text_html is None
    assert not obj.to_speakers.exists()


def test_U097_BB_05(ev):
    mail = QueuedMailFactory(event=ev, to="x@y.org")
    obj = post(mail, to="A@y.org, a@y.org ")
    assert obj.to == "a@y.org"


def test_U097_BB_06(ev):
    mail = QueuedMailFactory(event=ev, to="x@y.org")
    speaker = bare_speaker(ev, "s@x.org")
    obj = post(mail, to="S@X.org ")
    assert speaker in obj.to_speakers.all() and obj.to == ""


def test_U097_BB_07(ev):
    mail = QueuedMailFactory(event=ev, to="a@x.org")
    existing = with_existing_speaker(mail)
    obj = post(mail, to="")
    assert obj.to == "" and set(obj.to_speakers.all()) == {existing}


def test_U097_BB_08(ev):
    mail = QueuedMailFactory(event=ev, to="x@y.org")
    speaker = bare_speaker(ev, "s@x.org")
    obj = post(mail, to="s@x.org, other@y.org")
    obj.refresh_from_db()
    assert speaker in obj.to_speakers.all() and obj.to == "other@y.org"
