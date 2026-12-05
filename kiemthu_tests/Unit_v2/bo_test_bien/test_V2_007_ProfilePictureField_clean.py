"""V2-007 (ProfilePictureField.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: Input [self, value, initial] → file.size (MAX_SIZE=10485760) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U041 (ProfilePictureField.clean) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('size', [10485760, 10485759], ids=['U041-BB-15', 'U041-BB-16'])
def test_profile_picture_upload_size_ok(size):
    f = _png(size=size)
    assert ProfilePictureField().clean({"action": "upload", "file": f}) is f


def test_U041_BB_17():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": _png(size=10485761)})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Please do not upload files larger than 10 MB!"]
