# U228 (AvailabilitiesField._parse_availabilities_json) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('raw, expected', [('{"availabilities": []}', []), ('{"availabilities": [%s]}', [A1])], ids=['U228-BB-07', 'U228-BB-08'])
def test_parse_availabilities_ok(raw, expected):
    import json

    if "%s" in raw:
        raw = raw % tuple(json.dumps(a) for a in expected)
    assert AvailabilitiesField()._parse_availabilities_json(raw) == expected
