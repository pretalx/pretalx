# U109 (_resolve_fonts) — Bộ test Phân hoạch
from pathlib import Path
import pytest
from pretalx.submission.interfaces import cards
from pretalx.submission.interfaces.cards import SubmissionCard, _resolve_fonts
from tests.factories import EventFactory, SpeakerFactory, SpeakerRoleFactory, SubmissionFactory
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


DEFAULT = ("Titillium-Bold", "Muli", "Muli-Italic")

TTF = str(Path(cards.__file__).parents[2] / "static" / "fonts" / "mulish-v12-latin-ext-regular.ttf")

@pytest.fixture
def draw(mocker):
    para = mocker.patch.object(cards, "Paragraph")
    mocker.patch.object(cards.renderPDF, "draw")
    qr = mocker.spy(cards.qr, "QrCodeWidget")

    def run(speakers=(), **kwargs):
        sub = SubmissionFactory(**kwargs)
        for name in speakers:
            SpeakerRoleFactory(submission=sub, speaker=SpeakerFactory(event=sub.event, user__name=name))
        card = SubmissionCard(sub, {"Title": 1, "Speaker": 2, "Meta": 3}, 300, "Helvetica")
        card.canv = mocker.MagicMock()
        render = mocker.patch.object(card, "render_paragraph")
        card.draw()
        texts = [c.args[0] for c in para.call_args_list]
        return sub, card, render, texts, qr

    return run


def test_U109_BB_01():
    assert _resolve_fonts(None) == DEFAULT


@pytest.mark.django_db
def test_U109_BB_02():
    event = EventFactory()
    event.display_settings = {}
    assert _resolve_fonts(event) == DEFAULT


@pytest.mark.django_db
@pytest.mark.parametrize(
    "foo, bar, heading, text, unknown, expected",
    [
        (("regular", "bold"), ("regular", "italic"), "Foo", "Bar", False, ("Foo-Bold", "Bar", "Bar-Italic")),
        (("regular",), ("regular",), "Foo", "Bar", False, ("Foo", "Bar", "Bar")),
        (("bold",), ("italic",), "Foo", "Bar", False, DEFAULT),
        (("regular",), ("regular",), "Unknown", "Nope", True, DEFAULT),
    ],
    ids=["U109-BB-03", "U109-BB-04", "U109-BB-05", "U109-BB-06"],
)
def test_resolve_fonts_plugin(mocker, foo, bar, heading, text, unknown, expected):
    fonts = {
        "Foo": {v: {"truetype": "x.ttf"} for v in foo},
        "Bar": {v: {"truetype": "x.ttf"} for v in bar},
    }
    mocker.patch.object(cards, "get_fonts", return_value=fonts)
    mocker.patch.object(cards.finders, "find", return_value=TTF)
    event = EventFactory(display_settings={"heading_font": heading, "text_font": text})
    assert _resolve_fonts(event) == expected
