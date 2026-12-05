"""V2-310 (add_html_below_session_pages) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: display_settings['texts']['agenda_session_below'] (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U360 (add_html_below_session_pages) — Bộ test Biên & Cận biên


import pytest


from pretalx.common.templatetags.rich_text import rich_text


from pretalx.orga.receivers import add_html_below_session_pages


from tests.factories import SubmissionFactory


from tests.utils import make_request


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


def call_below(event):
    sub = SubmissionFactory(event=event)
    return add_html_below_session_pages(
        sender=event, request=make_request(event), submission=sub
    )


@pytest.mark.django_db
@pytest.mark.parametrize('text', ['a', 'ab'], ids=['U360-BB-05', 'U360-BB-06'])
def test_below_length(event, text):
    event.display_settings = {"texts": {"agenda_session_below": text}}
    result = call_below(event)
    assert result == rich_text(text)
    assert result != ""
