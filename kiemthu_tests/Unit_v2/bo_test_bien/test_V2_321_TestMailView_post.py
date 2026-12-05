"""V2-321 (TestMailView.post) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: len(settings.ADMINS) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U287 (TestMailView.post) — Bộ test Biên & Cận biên


import smtplib


import pytest


from django.urls import reverse


from pretalx.orga.views.admin import TestMailView


from tests.factories import UserFactory


from tests.utils import make_request, make_view


from tests.factories import EventFactory, TeamFactory, UserFactory


from tests.utils import make_orga_user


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


MOD = "pretalx.orga.views.admin"


@pytest.fixture
def mail_mocks(mocker):
    return mocker.patch(f"{MOD}.task_send_transient"), mocker.patch(f"{MOD}.messages")


def post(event, settings, admins):
    settings.ADMINS = admins
    request = make_request(event, user=UserFactory(is_administrator=True), method="post")
    return make_view(TestMailView, request).post(request)


@pytest.mark.django_db
@pytest.mark.parametrize('admins', [['a@x.org'], ['a@x.org', 'b@x.org']], ids=['U287-BB-06', 'U287-BB-07'])
def test_test_mail_success(event, settings, mail_mocks, admins):
    task, messages = mail_mocks
    response = post(event, settings, admins)
    kwargs = task.apply.call_args.kwargs["kwargs"]
    assert kwargs["to"] == admins
    assert kwargs["subject"] == "pretalx test email"
    assert kwargs["html"] is None
    msg = messages.success.call_args.args[1]
    assert msg == "Test email sent successfully to: " + ", ".join(admins)
    assert response.url == reverse("orga:admin.dashboard")
