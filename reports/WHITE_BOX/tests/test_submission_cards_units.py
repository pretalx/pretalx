from types import SimpleNamespace

import pytest

from pretalx.submission.interfaces import cards

pytestmark = pytest.mark.unit


class _DummyCanvas:
    def __init__(self):
        self.calls = []

    def rect(self, x, y, w, h):
        self.calls.append(("rect", x, y, w, h))

    def rotate(self, angle):
        self.calls.append(("rotate", angle))

    def setFont(self, name, size):
        self.calls.append(("setFont", name, size))

    def drawString(self, x, y, text):
        self.calls.append(("drawString", x, y, text))


def _make_submission(*, abstract="Some abstract", notes="Some notes", speakers=None):
    if speakers is None:
        speakers = [SimpleNamespace(get_display_name=lambda: "Alice")]
    return SimpleNamespace(
        submission_type=SimpleNamespace(name="Talk"),
        orga_urls=SimpleNamespace(
            quick_schedule=SimpleNamespace(
                full=lambda: "https://example.com/quick-schedule"
            )
        ),
        title="Sample Talk Title",
        sorted_speakers=speakers,
        get_duration=lambda: 30,
        code="ABC123",
        content_locale="en",
        state="accepted",
        abstract=abstract,
        notes=notes,
    )


@pytest.mark.parametrize(
    ("abstract", "notes", "speakers", "expected_paragraphs"),
    (
        (
            "An abstract",
            "Internal notes",
            [SimpleNamespace(get_display_name=lambda: "Alice")],
            5,
        ),
        ("", "", [], 3),
    ),
)
def test_submission_card_draw_renders_optional_sections(
    monkeypatch, abstract, notes, speakers, expected_paragraphs
):
    submission = _make_submission(abstract=abstract, notes=notes, speakers=speakers)
    styles = cards.get_style("Helvetica", "Helvetica", "Helvetica-Oblique")
    card = cards.SubmissionCard(submission, styles, width=100, heading_font_name="Helvetica")
    card.canv = _DummyCanvas()

    rendered_paragraphs = []
    pdf_draws = []

    monkeypatch.setattr(
        cards.renderPDF,
        "draw",
        lambda drawing, canv, x, y: pdf_draws.append((drawing, canv, x, y)),
    )
    monkeypatch.setattr(
        card,
        "render_paragraph",
        lambda paragraph, gap=2: rendered_paragraphs.append((paragraph.text, gap)),
    )

    card.draw()

    assert card.text_location == 0
    assert len(pdf_draws) == 1
    assert len(rendered_paragraphs) == expected_paragraphs
    assert rendered_paragraphs[0][1] == 10
    assert any(call[0] == "drawString" and call[3] == "Talk" for call in card.canv.calls)


def test_resolve_fonts_without_event_returns_defaults():
    assert cards._resolve_fonts(None) == ("Titillium-Bold", "Muli", "Muli-Italic")


def test_resolve_fonts_without_matching_settings_returns_defaults(monkeypatch):
    event = SimpleNamespace(display_settings={"heading_font": "Missing", "text_font": ""})
    monkeypatch.setattr(cards, "get_fonts", lambda ev: {"Other": {}})

    assert cards._resolve_fonts(event) == ("Titillium-Bold", "Muli", "Muli-Italic")


def test_resolve_fonts_when_plugin_fonts_lack_regular_variant(monkeypatch):
    event = SimpleNamespace(
        display_settings={"heading_font": "Head", "text_font": "Body"}
    )
    monkeypatch.setattr(cards, "get_fonts", lambda ev: {"Head": {}, "Body": {}})
    monkeypatch.setattr(cards, "_register_plugin_font", lambda name, data: set())

    assert cards._resolve_fonts(event) == ("Titillium-Bold", "Muli", "Muli-Italic")


@pytest.mark.parametrize(
    ("variants_by_font", "expected"),
    (
        (
            {"Head": {"regular", "bold"}, "Body": {"regular", "italic"}},
            ("Head-Bold", "Body", "Body-Italic"),
        ),
        (
            {"Head": {"regular"}, "Body": {"regular"}},
            ("Head", "Body", "Body"),
        ),
    ),
)
def test_resolve_fonts_uses_registered_variants(monkeypatch, variants_by_font, expected):
    event = SimpleNamespace(
        display_settings={"heading_font": "Head", "text_font": "Body"}
    )
    monkeypatch.setattr(cards, "get_fonts", lambda ev: {"Head": {}, "Body": {}})
    monkeypatch.setattr(
        cards, "_register_plugin_font", lambda name, data: variants_by_font[name]
    )

    assert cards._resolve_fonts(event) == expected
