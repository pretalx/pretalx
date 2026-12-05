# U228 (AvailabilitiesField._parse_availabilities_json) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('raw, expected', [('{"availabilities": [%s, %s, %s]}', [A1, A2, A3])], ids=['U228-BB-01'])
def test_parse_availabilities_ok(raw, expected):
    import json

    if "%s" in raw:
        raw = raw % tuple(json.dumps(a) for a in expected)
    assert AvailabilitiesField()._parse_availabilities_json(raw) == expected


def test_U228_BB_02():
    with pytest.raises(ValidationError) as exc:
        AvailabilitiesField()._parse_availabilities_json("{abc")
    assert exc.value.code == "invalid_json"
    assert _messages(exc)[0].startswith("Submitted availabilities are not valid JSON: ")


@pytest.mark.parametrize(
    "raw, detail",
    [
        ("[]", "Should be object, but is <class 'list'>"),
        ("{}", "`availabilities` should be a list, but is <class 'NoneType'>"),
        ('{"availabilities": {}}', "<class 'dict'>"),
    ],
    ids=["U228-BB-03", "U228-BB-04", "U228-BB-05"],
)
def test_parse_availabilities_invalid_format(raw, detail):
    with pytest.raises(ValidationError) as exc:
        AvailabilitiesField()._parse_availabilities_json(raw)
    assert exc.value.code == "invalid_format"
    assert detail in _messages(exc)[0]


@pytest.mark.xfail(
    reason="NGHI LỖI: json.loads(None) gây TypeError, không được bắt", strict=True
)
def test_U228_BB_06():
    with pytest.raises(ValidationError) as exc:
        AvailabilitiesField()._parse_availabilities_json(None)
    assert exc.value.code == "invalid_json"
