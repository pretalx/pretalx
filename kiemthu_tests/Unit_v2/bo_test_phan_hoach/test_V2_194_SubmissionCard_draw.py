"""V2-194 (SubmissionCard.draw) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: submission.title (độ dài sau escape), submission.abstract, submission.notes, sorted_speakers, ký tự đặc biệt trong text (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U255 (SubmissionCard.draw) — Bộ test Phân hoạch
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
def test_U255_BB_01(draw):
    sub, card, render, texts, qr = draw(title="Talk", abstract="", notes="", speakers=["A"])
    assert render.call_count == 3
    assert texts[:2] == ["Talk", "A"]
    card.canv.drawString.assert_called_once()
    assert card.canv.drawString.call_args.args[2] == str(sub.submission_type.name)
    assert qr.call_args.args[0] == sub.orga_urls.quick_schedule.full()


@pytest.mark.django_db
def test_U255_BB_02(draw):
    _, _, render, texts, _ = draw(title="a" * 250, abstract="abc", notes="n")
    assert render.call_count == 5
    assert texts[0] == "a" * 199 + "…"
    assert texts[1] == ""
    assert texts[3:] == ["abc", "n"]


@pytest.mark.django_db
def test_U255_BB_03(draw):
    _, _, render, texts, _ = draw(title="A-B", abstract="b" * 150, notes="n" * 150, speakers=["S"])
    assert render.call_count == 5
    assert texts[0] == "A-&hairsp;B"
    assert texts[3:] == ["b" * 139 + "…", "n" * 139 + "…"]


@pytest.mark.django_db
def test_U255_BB_04(draw):
    assert draw(title="A & C<")[3][0] == "A &amp; C&lt;"


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: _text cắt chuỗi sau khi escape, có thể cắt giữa entity HTML", strict=True)
def test_U255_BB_05(draw):
    assert draw(title="a" * 197 + "&b")[3][0] == "a" * 197 + "&amp;b"
