# U270 (DateTimeField.to_python) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('tz, value, expected_utc', [('America/New_York', '9999-12-31 18:59:59', dt.datetime(9999, 12, 31, 23, 59, 59)), ('Europe/Berlin', '0001-01-01 01:00:00', None), ('America/New_York', '9999-12-31 18:59:58', None), ('Europe/Berlin', '0001-01-01 01:00:01', None)], ids=['U270-BB-06', 'U270-BB-07', 'U270-BB-08', 'U270-BB-11'])
def test_datetime_to_python_boundary_ok(tz, value, expected_utc):
    timezone.activate(tz)
    result = DateTimeField().to_python(value)
    assert timezone.is_aware(result)
    if expected_utc:
        assert result.astimezone(dt.UTC) == expected_utc.replace(tzinfo=dt.UTC)


@pytest.mark.parametrize('tz, value', [('America/New_York', '9999-12-31 19:00:00'), ('Europe/Berlin', '0001-01-01 00:53:27')], ids=['U270-BB-09', 'U270-BB-10'])
def test_datetime_to_python_overflow(tz, value):
    timezone.activate(tz)
    with pytest.raises(ValidationError) as exc:
        DateTimeField().to_python(value)
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Enter a valid date/time."]
