import pytest

from pretalx.common.templatetags.rich_text import rich_text
from pretalx.orga.receivers import add_html_below_session_pages
from tests.factories import SubmissionFactory
from tests.utils import make_request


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


@pytest.mark.django_db
@pytest.mark.parametrize("text", ["a", "ab"], ids=["U360-BB-05", "U360-BB-06"])
def test_below_length(event, text):
    event.display_settings = {"texts": {"agenda_session_below": text}}
    result = call_below(event)
    assert result == rich_text(text)
    assert result != ""
