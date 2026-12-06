# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-194` (`SubmissionCard.draw`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/interfaces/cards.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_194_SubmissionCard_draw.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài tiêu đề bài nộp (submission.title) | Độ dài chuỗi (bước nhảy 1 ký tự) | 50 ký tự | 199, 200, 201 |
| Độ dài tóm tắt bài nộp (submission.abstract) | Độ dài chuỗi (bước nhảy 1 ký tự) | 80 ký tự | 139, 140, 141 |
| Độ dài ghi chú bài nộp (submission.notes) | Độ dài chuỗi (bước nhảy 1 ký tự) | 60 ký tự | 139, 140, 141 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Số diễn giả của bài nộp (submission.sorted_speakers), Ký tự đặc biệt trong văn bản.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Độ dài tiêu đề bài nộp (submission.title) | P1: Độ dài sau xử lý ≤ 200 ký tự (giữ nguyên); P2: Độ dài > 200 ký tự (cắt còn 199 ký tự + '…') | — |
| Độ dài tóm tắt bài nộp (submission.abstract) | P1: Rỗng hoặc None (không vẽ đoạn); P2: Độ dài ≤ 140 ký tự (giữ nguyên); P3: Độ dài > 140 ký tự (cắt còn 139 ký tự + '…') | — |
| Độ dài ghi chú bài nộp (submission.notes) | P1: Rỗng hoặc None (không vẽ đoạn); P2: Độ dài ≤ 140 ký tự (giữ nguyên); P3: Độ dài > 140 ký tự (cắt còn 139 ký tự + '…') | — |
| Số diễn giả của bài nộp (submission.sorted_speakers) | P1: Không có diễn giả (0 người); P2: Có từ 1 diễn giả trở lên | — |
| Ký tự đặc biệt trong văn bản | P1: Chứa dấu gạch nối '-' (chèn khoảng trắng mảnh &hairsp;); P2: Chứa '<' hoặc '&' (thoát ký tự HTML) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-194-BB-01` | Phân hoạch | title: P1; abstract: P1; notes: P1; sorted_speakers: P2 | submission title='Talk', 1 speaker 'A', abstract='', notes=''; canvas mock | card.draw() | Gọi render_paragraph đúng 3 lần (title, speakers, meta); drawString loại phiên; vẽ QR với url quick_schedule | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-02` | Phân hoạch | title: P2; abstract: P2; notes: P2; sorted_speakers: P1 | title='a'*250, abstract='abc', notes='n', không speaker; canvas mock | card.draw() | render_paragraph gọi 5 lần; title = 'a'*199 + '…'; đoạn speakers rỗng ''; abstract 'abc', notes 'n' không cắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-03` | Phân hoạch | title: P1; abstract: P3; notes: P3; sorted_speakers: P2; ký tự: P1 | title='A-B', abstract='b'*150, notes='n'*150, 1 speaker | card.draw() | render_paragraph gọi 5 lần; title='A-&hairsp;B'; abstract='b'*139+'…'; notes='n'*139+'…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-04` | Phân hoạch | title: P1; ký tự: P2 | title='A & C<' | card.draw() | Text title = 'A &amp; C&lt;' (đã escape) | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-05` | Phân hoạch | title: P1; ký tự: P2 (sát biên) | title='a'*197 + '&b' (199 ký tự gốc, 203 sau escape) | card.draw() | Mong đợi không cắt (gốc < 200); thực tế cắt sau escape thành '...&am…' làm hỏng entity [NGHI LỖI: _text cắt chuỗi sau khi escape, đếm sai độ dài và có thể cắt giữa entity HTML] | Fail (NGHI LỖI: _text cắt chuỗi sau khi escape, có thể cắt giữa entity HTML) | **Fail** |
| `V2-194-BB-06` | Biên | title: len=200 (P1) | title='a'*200 | card.draw() | Paragraph title text = 'a'*200 không cắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-07` | Biên | abstract: len=140 (P2) | abstract='b'*140 | card.draw() | Paragraph abstract text = 'b'*140 không cắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-08` | Cận biên | title: len=201 (P2) | title='a'*201 | card.draw() | Paragraph title = 'a'*199 + '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-09` | Cận biên | title: len=199 (P1) | title='a'*199 | card.draw() | Paragraph title text = 'a'*199 không cắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-10` | Cận biên | abstract: len=141 (P3) | abstract='b'*141 | card.draw() | Paragraph abstract = 'b'*139 + '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-11` | Cận biên | notes: len=141 (P3) | notes='n'*141 | card.draw() | Paragraph notes = 'n'*139 + '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-12` | Cận biên | abstract: len=139 (P2) | abstract='b'*139 | card.draw() | Paragraph abstract text = 'b'*139 không cắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-13` | Biên | notes: len=140 (P2) | notes='n'*140 | card.draw() | Paragraph notes text = 'n'*140 không cắt | Đúng như kết quả mong đợi | **Pass** |
| `V2-194-BB-14` | Cận biên | notes: len=139 (P2) | notes='n'*139 | card.draw() | Paragraph notes text = 'n'*139 không cắt | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_194_SubmissionCard_draw.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_194_SubmissionCard_draw.py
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
```
