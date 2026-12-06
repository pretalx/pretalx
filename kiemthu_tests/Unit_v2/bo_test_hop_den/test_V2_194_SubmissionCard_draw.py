"""V2-194 (SubmissionCard.draw) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): submission.title (độ dài sau escape), submission.abstract, submission.notes
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sorted_speakers, ký tự đặc biệt trong text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.submission.interfaces import cards
from pretalx.submission.interfaces.cards import SubmissionCard

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.fixture
def draw(monkeypatch):
    captured_texts = []
    orig_paragraph = cards.Paragraph

    def spy_paragraph(text, *args, **kwargs):
        captured_texts.append(text)
        return orig_paragraph(text, *args, **kwargs)

    qr_urls = []
    orig_qr = cards.qr.QrCodeWidget

    def spy_qr(url, *args, **kwargs):
        qr_urls.append(url)
        return orig_qr(url, *args, **kwargs)

    monkeypatch.setattr(cards, "Paragraph", spy_paragraph)
    monkeypatch.setattr(cards.renderPDF, "draw", lambda *args, **kwargs: None)
    monkeypatch.setattr(cards.qr, "QrCodeWidget", spy_qr)

    def run(speakers=(), title="Talk", abstract="", notes=""):
        captured_texts.clear()
        qr_urls.clear()
        sub = SimpleNamespace(
            submission_type=SimpleNamespace(name="Talk"),
            orga_urls=SimpleNamespace(
                quick_schedule=SimpleNamespace(
                    full=lambda: "https://example.com/orga/schedule/quick/ABC123/"
                )
            ),
            title=title,
            sorted_speakers=[SimpleNamespace(get_display_name=lambda n=name: n) for name in speakers],
            get_duration=lambda: 30,
            code="ABC123",
            content_locale="en",
            state="accepted",
            abstract=abstract,
            notes=notes,
        )
        styles = cards.get_style("Helvetica", "Helvetica", "Helvetica-Oblique")
        card = SubmissionCard(sub, styles, 300, "Helvetica")
        card.canv = MagicMock()
        render = MagicMock()
        monkeypatch.setattr(card, "render_paragraph", render)
        card.draw()
        return sub, card, render, list(captured_texts), list(qr_urls)

    return run


def test_V2_194_BB_01(draw):
    sub, card, render, texts, qr_urls = draw(title="Talk", abstract="", notes="", speakers=["A"])
    assert render.call_count == 3
    assert texts[:2] == ["Talk", "A"]
    card.canv.drawString.assert_called_once()
    assert card.canv.drawString.call_args.args[2] == str(sub.submission_type.name)
    assert qr_urls[-1] == sub.orga_urls.quick_schedule.full()


def test_V2_194_BB_02(draw):
    _, _, render, texts, _ = draw(title="a" * 250, abstract="abc", notes="n")
    assert render.call_count == 5
    assert texts[0] == "a" * 199 + "…"
    assert texts[1] == ""
    assert texts[3:] == ["abc", "n"]


def test_V2_194_BB_03(draw):
    _, _, render, texts, _ = draw(title="A-B", abstract="b" * 150, notes="n" * 150, speakers=["S"])
    assert render.call_count == 5
    assert texts[0] == "A-&hairsp;B"
    assert texts[3:] == ["b" * 139 + "…", "n" * 139 + "…"]


def test_V2_194_BB_04(draw):
    assert draw(title="A & C<")[3][0] == "A &amp; C&lt;"


# NGHI LỖI: _text cắt chuỗi sau khi escape, có thể cắt giữa entity HTML
def test_V2_194_BB_05(draw):
    assert draw(title="a" * 197 + "&b")[3][0] == "a" * 197 + "&amp;b"


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize("title, expected", [("a" * 200, "a" * 200), ("a" * 201, "a" * 199 + "…"), ("a" * 199, "a" * 199)], ids=["V2-194-BB-06", "V2-194-BB-08", "V2-194-BB-09"])
def test_card_title_length(draw, title, expected):
    assert draw(title=title)[3][0] == expected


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
    ids=["V2-194-BB-07", "V2-194-BB-10", "V2-194-BB-11", "V2-194-BB-12", "V2-194-BB-13", "V2-194-BB-14"],
)
def test_card_meta_length(draw, field, value, expected):
    assert draw(**{field: value})[3][-1] == expected
