"""V2-237 (CssField.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value (list [upload, text]), required, _current_text (CSS hiện có), nội dung CSS
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt

import io

import pytest

from django.core.files import File

from django.core.files.base import ContentFile

from django.core.files.uploadedfile import SimpleUploadedFile

from django.forms import ValidationError

from django.test import override_settings

from django.utils import timezone

from PIL import Image

from pretalx.common.forms.fields import (
    AvailabilitiesField,
    CssField,
    DateTimeField,
    ImageField,
    ProfilePictureField,
)

from tests.factories import ProfilePictureFactory, UserFactory

INVALID_IMAGE = (
    "Upload a valid image. The file you uploaded was either not an image or a "
    "corrupted image."
)

def _png_bytes():
    buf = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buf, format="PNG")
    return buf.getvalue()

def _png(name="a.png", size=None, content_type="image/png"):
    f = SimpleUploadedFile(name, _png_bytes(), content_type)
    if size is not None:
        f.size = size
    return f

def _messages(exc):
    return [str(m) for m in exc.value.messages]

def _css(current="", required=False):
    field = CssField(required=required)
    field._current_text = current
    return field

A1 = {"start": "2024-01-01T10:00", "end": "2024-01-01T12:00"}

A2 = {"start": "2024-01-02T10:00", "end": "2024-01-02T12:00"}

A3 = {"start": "2024-01-03T10:00", "end": "2024-01-03T12:00"}

def test_V2_237_BB_01():
    field = _css()
    assert field.clean([None, ""]) is None
    assert field._needs_validation_tail is True
    field.validate(None)

def test_V2_237_BB_02():
    with pytest.raises(ValidationError, match="This field is required."):
        _css(required=True).clean([None, ""])

def test_V2_237_BB_03():
    upload = SimpleUploadedFile("a.css", b"body{color:red}")
    assert _css().clean([upload, ""]) is upload

def test_V2_237_BB_04():
    result = _css().clean([None, "body{color:blue}"])
    assert isinstance(result, ContentFile)
    assert result.name == "custom.css"
    result.seek(0)
    assert result.read() == b"body{color:blue}"

def test_V2_237_BB_05():
    assert _css(current="body{color:red}").clean([None, "body{color:red}\r\n"]) is None

def test_V2_237_BB_06():
    assert _css().clean([False, ""]) is False

def test_V2_237_BB_07():
    # SAI_BANG_A: 'body{' hợp lệ với cssutils, dùng 'body{color:}' để gây lỗi parser
    with pytest.raises(ValidationError) as exc:
        _css().clean([None, "body{color:}"])
    assert _messages(exc)[0].startswith("Property: No property value found")

def test_V2_237_BB_08():
    with pytest.raises(ValidationError, match="Enter a list of values."):
        _css().clean("abc")
