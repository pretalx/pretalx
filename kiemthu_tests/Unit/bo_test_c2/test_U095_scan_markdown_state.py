# U095 (_scan_markdown_state) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.mail.domain.preview import (
    _STATE_CODE,
    _STATE_LINK_TARGET,
    _STATE_TEXT,
    _scan_markdown_state,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "initial_state", "expected_state"),
    (
        ("", _STATE_TEXT, _STATE_TEXT),
        ("plain text", _STATE_TEXT, _STATE_TEXT),
        ("`code", _STATE_TEXT, _STATE_CODE),
        ("`code`", _STATE_TEXT, _STATE_TEXT),
        ("still in code", _STATE_CODE, _STATE_CODE),
        ("close`", _STATE_CODE, _STATE_TEXT),
        ("`code\nnext line", _STATE_TEXT, _STATE_TEXT),
        ("[label](https://example.com", _STATE_TEXT, _STATE_LINK_TARGET),
        ("[label](https://example.com)", _STATE_TEXT, _STATE_TEXT),
        ("still in target", _STATE_LINK_TARGET, _STATE_LINK_TARGET),
        ("end)", _STATE_LINK_TARGET, _STATE_TEXT),
        ("(not a link)", _STATE_TEXT, _STATE_TEXT),
        ("foo(bar)", _STATE_TEXT, _STATE_TEXT),
    ),
)
def test_scan_markdown_state(text, initial_state, expected_state):
    assert _scan_markdown_state(text, initial_state) == expected_state
