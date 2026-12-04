from types import SimpleNamespace

from pretalx.agenda.html_export import event_talk_urls


def _make_talk(slug, resources=()):
    return SimpleNamespace(
        urls=SimpleNamespace(public=f"/{slug}/", ical=f"/{slug}.ics"),
        public_resources=list(resources),
    )


def test_U201_BB_01():
    talk1 = _make_talk("t1")
    event = SimpleNamespace(talks=[talk1])
    assert list(event_talk_urls(event)) == [talk1.urls.public, talk1.urls.ical]


def test_U201_BB_02():
    res = SimpleNamespace(resource=SimpleNamespace(url="/media/a.pdf"))
    talk1 = _make_talk("t1", resources=[res])
    talk2 = _make_talk("t2")
    event = SimpleNamespace(talks=[talk1, talk2])
    assert list(event_talk_urls(event)) == [
        talk1.urls.public,
        talk1.urls.ical,
        "/media/a.pdf",
        talk2.urls.public,
        talk2.urls.ical,
    ]


def test_U201_BB_03():
    res = SimpleNamespace(resource=None, link="https://x")
    talk1 = _make_talk("t1", resources=[res])
    event = SimpleNamespace(talks=[talk1])
    assert list(event_talk_urls(event)) == [talk1.urls.public, talk1.urls.ical]


def test_U201_BB_04():
    res = SimpleNamespace(resource=SimpleNamespace(url=""))
    talk1 = _make_talk("t1", resources=[res])
    event = SimpleNamespace(talks=[talk1])
    assert list(event_talk_urls(event)) == [talk1.urls.public, talk1.urls.ical]


def test_U201_BB_05():
    event = SimpleNamespace(talks=[])
    assert list(event_talk_urls(event)) == []


def test_U201_BB_06():
    talk1 = _make_talk("t1")
    event = SimpleNamespace(talks=[talk1])
    assert list(event_talk_urls(event)) == [talk1.urls.public, talk1.urls.ical]
