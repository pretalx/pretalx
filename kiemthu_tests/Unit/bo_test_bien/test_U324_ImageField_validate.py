# U324 (ImageField.validate) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('size', [10485760, 10485759], ids=['U324-BB-07', 'U324-BB-08'])
def test_image_field_size_ok(size):
    ImageField(required=False, max_size=10485760).validate(_png(size=size))


def test_U324_BB_09():
    with pytest.raises(ValidationError) as exc:
        ImageField(required=False, max_size=10485760).validate(_png(size=10485761))
    assert _messages(exc) == ["Please do not upload files larger than 10.0MB!"]
