# U201 (event_talk_urls) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.agenda.html_export import event_talk_urls


pytestmark = pytest.mark.unit


def test_event_talk_urls_resource_branches():
    talk = SimpleNamespace(
        urls=SimpleNamespace(public="/talk/", ical="/talk.ics"),
        public_resources=[
            SimpleNamespace(resource=None),
            SimpleNamespace(resource=SimpleNamespace(url="")),
            SimpleNamespace(resource=SimpleNamespace(url="/resource.pdf")),
        ],
    )

    list(event_talk_urls(SimpleNamespace(talks=[talk])))
