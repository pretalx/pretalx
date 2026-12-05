"""V2-310 (add_html_below_session_pages) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: display_settings['texts']['agenda_session_below'] (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U360 (add_html_below_session_pages) — Bộ test Phân hoạch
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
def test_U360_BB_01(event):
    event.display_settings = {"texts": {"agenda_session_below": "**Hi**"}}
    assert "<strong>Hi</strong>" in call_below(event)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "settings",
    [{}, {"texts": {"agenda_session_below": ""}}],
    ids=["U360-BB-02", "U360-BB-03"],
)
def test_below_empty(event, settings):
    event.display_settings = settings
    assert call_below(event) == ""


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không xử lý texts=None (AttributeError)", strict=True)
def test_U360_BB_04(event):
    event.display_settings = {"texts": None}
    assert call_below(event) == ""
