# U249 (MailDetail.form_valid) — Bộ test Phân hoạch
import pytest
from django.contrib import messages
from django.contrib.messages import get_messages
from tests.factories import EventFactory, QueuedMailFactory
from tests.utils import make_orga_user
from tests.factories import EventFactory, TeamFactory, UserFactory


@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


SAVED = "The email has been saved. When you send it, the updated text will be used."

@pytest.fixture
def mail_ctx(client):
    event = EventFactory()
    mail = QueuedMailFactory(event=event, to="a@example.com", subject="Old")
    client.force_login(make_orga_user(event, can_change_submissions=True))
    return client, event, mail

def _post(client, mail, action, subject="New"):
    data = {"to": "a@example.com", "cc": "", "bcc": "", "reply_to": "", "subject": subject, "text": "Body"}
    if action is not None:
        data["form"] = action
    return client.post(mail.urls.base, data=data)

def _msgs(response, level=None):
    return [str(m) for m in get_messages(response.wsgi_request) if level is None or m.level == level]


@pytest.mark.django_db
def test_U249_BB_01(mail_ctx, mocker):
    client, event, mail = mail_ctx
    mocker.patch("pretalx.orga.views.mails.get_send_mail_exceptions", return_value=None)
    send = mocker.patch("pretalx.orga.views.mails.send_draft")
    response = _post(client, mail, "send")
    mail.refresh_from_db()
    assert mail.subject == "New"
    assert send.call_args.args[0].pk == mail.pk
    assert "The email has been sent." in _msgs(response, messages.SUCCESS)
    assert response.status_code == 302


@pytest.mark.django_db
@pytest.mark.parametrize('errors', [['e1', 'e2', 'e3']], ids=['U249-BB-02'])
def test_mail_detail_send_blocked(mail_ctx, mocker, errors):
    client, event, mail = mail_ctx
    mocker.patch("pretalx.orga.views.mails.get_send_mail_exceptions", return_value=errors)
    send = mocker.patch("pretalx.orga.views.mails.send_draft")
    response = _post(client, mail, "send")
    mail.refresh_from_db()
    assert mail.subject == "New"
    assert _msgs(response, messages.ERROR) == errors
    send.assert_not_called()
    assert response.status_code == 302
    assert response.url == event.orga_urls.outbox


@pytest.mark.django_db
@pytest.mark.parametrize("action", ["save", "foo"], ids=["U249-BB-03", "U249-BB-04"])
def test_mail_detail_save(mail_ctx, mocker, action):
    client, event, mail = mail_ctx
    send = mocker.patch("pretalx.orga.views.mails.send_draft")
    response = _post(client, mail, action, subject="Brand new")
    mail.refresh_from_db()
    assert mail.subject == "Brand new"
    assert mail.event_id == event.pk
    assert SAVED in _msgs(response, messages.SUCCESS)
    send.assert_not_called()
