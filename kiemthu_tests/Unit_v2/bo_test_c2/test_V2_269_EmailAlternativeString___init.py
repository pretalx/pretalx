# V2-269 (EmailAlternativeString.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.text.formatting import EmailAlternativeString

pytestmark = pytest.mark.unit


def test_c2_branch_L53_L54_plain_not_str_raises_type_error():
    self_stub = SimpleNamespace()
    with pytest.raises(TypeError) as exc_info:
        EmailAlternativeString.__init__(self_stub, 42, "<p>ok</p>")
    assert "plain='int'" in str(exc_info.value)
    assert "html='str'" in str(exc_info.value)


def test_c2_branch_L53_L54_html_not_str_raises_type_error():
    self_stub = SimpleNamespace()
    with pytest.raises(TypeError) as exc_info:
        EmailAlternativeString.__init__(self_stub, "ok", None)
    assert "plain='str'" in str(exc_info.value)
    assert "html='NoneType'" in str(exc_info.value)


def test_c2_branch_L53_L59_both_str_assigns_attributes():
    self_stub = SimpleNamespace()
    result = EmailAlternativeString.__init__(self_stub, "hello", "<b>hello</b>")
    assert result is None
    assert self_stub.plain == "hello"
    assert self_stub.html == "<b>hello</b>"
