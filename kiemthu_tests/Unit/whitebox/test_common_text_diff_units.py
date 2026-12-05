import pytest

from pretalx.common.text import diff

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "expected"),
    (
        ("", False),
        (None, False),
        (123, False),
        ("plain text only", False),
        ("*bold*", True),
        ("# Heading", True),
        ("line1\nline2", True),
        ("[link](https://example.com)", True),
    ),
)
def test_detect_markdown(text, expected):
    assert diff.detect_markdown(text) is expected


def test_render_diff_non_diff_without_markdown():
    result = diff.render_diff(None, "*new*", markdown=False)

    assert result == {"is_diff": False}


def test_render_diff_non_diff_renders_markdown_when_present(monkeypatch):
    monkeypatch.setattr(diff, "render_markdown", lambda value: f"<md>{value}</md>")

    result_both = diff.render_diff("*old*", "*new*", threshold=100, markdown=True)
    result_neither = diff.render_diff("old", "new", threshold=100, markdown=True)

    assert result_both == {
        "is_diff": False,
        "old_html": "<md>*old*</md>",
        "new_html": "<md>*new*</md>",
    }
    assert result_neither == {"is_diff": False}


def test_render_diff_plain_text_word_diff(monkeypatch):
    called = []
    monkeypatch.setattr(diff, "render_markdown", lambda value: called.append(value) or value)

    result = diff.render_diff("hello old world", "hello new world", markdown=True)

    assert result["is_diff"] is True
    assert "<del>old</del>" in result["old_html"]
    assert "<ins>new</ins>" in result["new_html"]
    assert called == []


def test_render_diff_markdown_diff_invokes_render_markdown(monkeypatch):
    monkeypatch.setattr(diff, "render_markdown", lambda value: f"<rendered>{value}</rendered>")

    result = diff.render_diff("*hello* old", "*hello* new", markdown=True)

    assert result["is_diff"] is True
    assert result["old_html"].startswith("<rendered>")
    assert "<del>old</del>" in result["old_html"]
    assert result["new_html"].startswith("<rendered>")
    assert "<ins>new</ins>" in result["new_html"]
