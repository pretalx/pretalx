# U201 (event_talk_urls) — Bộ test Biên & Cận biên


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


def test_U201_BB_06():
    talk1 = _make_talk("t1")
    event = SimpleNamespace(talks=[talk1])
    assert list(event_talk_urls(event)) == [talk1.urls.public, talk1.urls.ical]
