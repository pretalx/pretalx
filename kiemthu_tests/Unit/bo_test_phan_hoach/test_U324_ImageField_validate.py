# U324 (ImageField.validate) — Bộ test Phân hoạch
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


def test_U324_BB_01():
    ImageField(required=False).validate(_png("A.PNG"))


def test_U324_BB_02(mocker):
    mock = mocker.patch("pretalx.common.forms.fields.validate_image")
    ImageField(required=False).validate(File(io.BytesIO(b"x"), name="x.png"))
    mock.assert_not_called()


def test_U324_BB_03():
    ImageField(required=False).validate(None)


def test_U324_BB_04():
    with pytest.raises(ValidationError) as exc:
        ImageField(required=False).validate(SimpleUploadedFile("a.png", b"not an image"))
    assert INVALID_IMAGE in _messages(exc)


def test_U324_BB_05():
    with pytest.raises(ValidationError, match="This field is required."):
        ImageField(required=True).validate(None)


def test_U324_BB_06():
    svg = SimpleUploadedFile("a.svg", b"<svg></svg>", "image/svg+xml")
    with pytest.raises(ValidationError) as exc:
        ImageField(required=False).validate(svg)
    assert _messages(exc) == [
        "This filetype (.svg) is not allowed, it has to be one of the following: "
        ".png, .jpg, .jpeg, .gif, .webp"
    ]
