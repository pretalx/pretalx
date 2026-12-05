# U270 (DateTimeField.to_python) — Bộ test Phân hoạch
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


def test_U270_BB_01():
    assert DateTimeField().to_python("") is None


@override_settings(USE_TZ=True)
@pytest.mark.parametrize(
    "value",
    ["2024-05-01 10:00:00", dt.datetime(2024, 5, 1, 10, 0)],
    ids=["U270-BB-02", "U270-BB-03"],
)
def test_datetime_to_python_utc(value):
    timezone.activate("UTC")
    result = DateTimeField().to_python(value)
    assert result == dt.datetime(2024, 5, 1, 10, 0, tzinfo=dt.UTC)
    assert timezone.is_aware(result)


def test_U270_BB_04():
    with pytest.raises(ValidationError) as exc:
        DateTimeField().to_python("not a date")
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Enter a valid date/time."]


@pytest.mark.parametrize('tz, value', [('America/New_York', dt.datetime(9999, 12, 31, 23, 0))], ids=['U270-BB-05'])
def test_datetime_to_python_overflow(tz, value):
    timezone.activate(tz)
    with pytest.raises(ValidationError) as exc:
        DateTimeField().to_python(value)
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Enter a valid date/time."]
