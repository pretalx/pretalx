"""V2-194 (SubmissionCard.draw) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): submission.title (độ dài sau escape), submission.abstract, submission.notes
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sorted_speakers, ký tự đặc biệt trong text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from pathlib import Path
import pytest
from pretalx.submission.interfaces import cards
from pretalx.submission.interfaces.cards import SubmissionCard, _resolve_fonts
from tests.factories import EventFactory, SpeakerFactory, SpeakerRoleFactory, SubmissionFactory
from tests.factories import EventFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
@pytest.mark.parametrize('title, expected', [('a' * 200, 'a' * 200), ('a' * 201, 'a' * 199 + '…'), ('a' * 199, 'a' * 199)], ids=['U255-BB-06', 'U255-BB-08', 'U255-BB-09'])
def test_card_title_length(draw, title, expected):
    assert draw(title=title)[3][0] == expected

@pytest.mark.django_db
@pytest.mark.parametrize(
    "field, value, expected",
    [
        ("abstract", "b" * 140, "b" * 140),
        ("abstract", "b" * 141, "b" * 139 + "…"),
        ("notes", "n" * 141, "n" * 139 + "…"),
        ("abstract", "b" * 139, "b" * 139),
        ("notes", "n" * 140, "n" * 140),
        ("notes", "n" * 139, "n" * 139),
    ],
    ids=["U255-BB-07", "U255-BB-10", "U255-BB-11", "U255-BB-12", "U255-BB-13", "U255-BB-14"],
)
def test_card_meta_length(draw, field, value, expected):
    assert draw(**{field: value})[3][-1] == expected
