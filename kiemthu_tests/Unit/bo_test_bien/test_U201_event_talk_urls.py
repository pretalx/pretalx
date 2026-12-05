# U201 (event_talk_urls) — Bộ test Biên
from types import SimpleNamespace
from pretalx.agenda.html_export import event_talk_urls


def _make_talk(slug, resources=()):
    return SimpleNamespace(
        urls=SimpleNamespace(public=f"/{slug}/", ical=f"/{slug}.ics"),
        public_resources=list(resources),
    )


def test_U201_BB_05():
    event = SimpleNamespace(talks=[])
    assert list(event_talk_urls(event)) == []
