# U255 (SubmissionCard.draw) — Bộ test Biên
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


@pytest.mark.django_db
@pytest.mark.parametrize('title, expected', [('a' * 200, 'a' * 200)], ids=['U255-BB-06'])
def test_card_title_length(draw, title, expected):
    assert draw(title=title)[3][0] == expected


@pytest.mark.django_db
@pytest.mark.parametrize('field, value, expected', [('abstract', 'b' * 140, 'b' * 140)], ids=['U255-BB-07'])
def test_card_meta_length(draw, field, value, expected):
    assert draw(**{field: value})[3][-1] == expected
