"""V2-269 (EmailAlternativeString.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): plain, html
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
