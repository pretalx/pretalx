"""V2-194 (SubmissionCard.draw) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: submission.title (độ dài sau escape), submission.abstract, submission.notes (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U255 (SubmissionCard.draw) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('title, expected', [('a' * 200, 'a' * 200), ('a' * 201, 'a' * 199 + '…'), ('a' * 199, 'a' * 199)], ids=['U255-BB-06', 'U255-BB-08', 'U255-BB-09'])
def test_card_title_length(draw, title, expected):
    assert draw(title=title)[3][0] == expected


@pytest.mark.django_db
@pytest.mark.parametrize('field, value, expected', [('abstract', 'b' * 140, 'b' * 140), ('notes', 'n' * 141, 'n' * 139 + '…')], ids=['U255-BB-07', 'U255-BB-11'])
def test_card_meta_length(draw, field, value, expected):
    assert draw(**{field: value})[3][-1] == expected


@pytest.mark.django_db
def test_U255_BB_10(draw):
    assert draw(abstract="b" * 141)[3][-1] == "b" * 139 + "…"
    assert draw(abstract="b" * 139)[3][-1] == "b" * 139
