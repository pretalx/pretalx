import pytest

from pretalx.mail.domain.preview import _scan_markdown_state


@pytest.mark.parametrize(
    "text, state, expected",
    [
        ("", 2, 2),
        ("abc", 0, 0),
        ("abc`", 2, 0),
        ("[a](x", 0, 1),
        ("x\nabc", 1, 0),
        ("", 2, 2),
        ("`", 0, 2),
        ("](", 0, 1),
        ("(", 0, 0),
    ],
    ids=[f"U095-BB-0{i}" for i in range(1, 10)],
)
def test_scan_markdown_state(text, state, expected):
    assert _scan_markdown_state(text, state) == expected
