"""V2-238 (CssField.has_changed) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): disabled, data[0] (upload), data[1] (text) so với text của initial, data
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

def test_V2_238_BB_01():
    field = CssField(disabled=True)
    assert field.has_changed(None, [SimpleUploadedFile("a.css", b""), "x"]) is False

def test_V2_238_BB_02():
    assert CssField().has_changed(None, [SimpleUploadedFile("a.css", b""), ""]) is True

def test_V2_238_BB_03():
    initial = ContentFile(b"a{}", name="a.css")
    assert CssField().has_changed(initial, [None, "b{}"]) is True

def test_V2_238_BB_04():
    assert CssField().has_changed(None, None) is False
