"""V2-269 (EmailAlternativeString.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: plain, html (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-269 (EmailAlternativeString.__init__) — Bộ test Phân hoạch
import pytest

from pretalx.common.text.formatting import EmailAlternativeString


@pytest.mark.parametrize(
    ("plain", "html"),
    [
        ("Hello", "<p>Hello</p>"),
        ("", ""),
    ],
    ids=["V2-269-BB-01", "V2-269-BB-02"],
)
def test_email_alternative_string_init_valid(plain, html):
    obj = EmailAlternativeString(plain, html)
    assert obj.plain == plain
    assert obj.html == html


@pytest.mark.parametrize(
    ("plain", "html", "expected_snippet"),
    [
        (123, "<p>Hi</p>", "plain='int', html='str'"),
        ("Hi", None, "plain='str', html='NoneType'"),
        (b"a", b"b", "plain='bytes', html='bytes'"),
    ],
    ids=["V2-269-BB-03", "V2-269-BB-04", "V2-269-BB-05"],
)
def test_email_alternative_string_init_invalid(plain, html, expected_snippet):
    with pytest.raises(TypeError) as exc_info:
        EmailAlternativeString(plain, html)
    assert expected_snippet in str(exc_info.value)
